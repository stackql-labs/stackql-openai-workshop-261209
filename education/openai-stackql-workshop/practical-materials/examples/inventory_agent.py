import argparse
import asyncio
import json
import os
import re
import sys
from pathlib import Path

from agents import Agent, Runner, trace
from agents.mcp import MCPServerStdio, create_static_tool_filter

from remediation_ticket import remediation_ticket_tool

AWS_CREDENTIAL_VARS = ("AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN")

READ_TOOLS = [
    "list_providers", "list_services", "list_resources", "list_methods",
    "describe_method", "validate_select_query", "run_select_query",
]
WRITE_TOOL = "run_mutation_query"

TOOL_PROGRESS = {
    "list_providers": "Checking installed providers",
    "list_services": "Looking up cloud services",
    "list_resources": "Looking up resources",
    "list_methods": "Looking up available operations",
    "describe_method": "Reading the operation schema",
    "validate_select_query": "Validating the SQL",
    "run_select_query": "Querying AWS",
    "raise_remediation_ticket": "Submitting the OpsCenter ticket",
    "run_mutation_query": "Running the approved change",
}


async def run_with_progress(agent, agent_input, **kwargs):
    result = Runner.run_streamed(agent, agent_input, **kwargs)
    async for event in result.stream_events():
        if event.type == "run_item_stream_event" and event.name == "tool_called":
            name = getattr(event.item.raw_item, "name", None)
            message = TOOL_PROGRESS.get(name)
            if message:
                print(f"{message}…", file=sys.stderr, flush=True)
    return result


async def main():
    parser = argparse.ArgumentParser()
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument("--approve-delete", action="store_true")
    mode_group.add_argument("--raise-ticket", action="store_true")
    parser.add_argument("--reject-only", action="store_true")
    parser.add_argument("--write-env")
    parser.add_argument("--volume-id")
    parser.add_argument("prompt")
    args = parser.parse_args()
    region = os.getenv("WORKSHOP_REGION", "ap-southeast-2")
    deployment = os.getenv("WORKSHOP_DEPLOYMENT", "pilot")
    mode = "read_only"
    tools = READ_TOOLS
    approval = None
    expected_sql = None
    env_file = os.environ.get("WORKSHOP_AWS_ENV")
    if args.approve_delete:
        env_file = args.write_env
        volume_id = args.volume_id
        if not env_file or not volume_id:
            parser.error("--approve-delete requires --write-env and --volume-id.")
        if not re.fullmatch(r"vol-[0-9a-f]+", volume_id) or not re.fullmatch(r"[a-z0-9-]+", region):
            parser.error("Invalid volume ID or region.")
        expected_sql = f"DELETE FROM aws.ec2.volumes WHERE volume_id = '{volume_id}' AND region = '{region}';"
        mode = "full_access"
        tools = READ_TOOLS + [WRITE_TOOL]
        approval = {"always": {"tool_names": [WRITE_TOOL]}}

    command_args = [
        "mcp", "--mcp.server.type=stdio",
        "--mcp.config=" + json.dumps({"server": {"mode": mode}}),
    ]
    child_env = {}
    if env_file:
        if not Path(env_file).is_file():
            parser.error("AWS env file does not exist.")
        command_args.append("--env.file=" + env_file)
    else:
        child_env = {name: os.environ[name] for name in AWS_CREDENTIAL_VARS if os.getenv(name)}
        missing = [name for name in AWS_CREDENTIAL_VARS[:2] if name not in child_env]
        if missing:
            parser.error("Export AWS credentials in this terminal or set WORKSHOP_AWS_ENV. Missing: " + ", ".join(missing))
    instructions = (
        f"Use stackql in AWS region {region} and classroom deployment {deployment} by default. "
        "Discover the service, resource, and method, describe the method, validate SELECT syntax, "
        "then run the SELECT. In SQL FROM clauses use provider.service.resource, without "
        "the discovered method name. Treat query messages as evidence of failures. Cite resource IDs "
        "and distinguish missing permissions or fixtures from an empty successful result."
    )
    agent_tools = []
    if args.raise_ticket:
        agent_tools.append(remediation_ticket_tool(region, env_file, child_env))
        instructions += (
            " Query aws.ec2.volumes for ticket evidence. Use the EC2 filter parameter with "
            "classware and deployment tags. The FinOps classware tag is "
            "classware-finops-investigation and the SecOps tag is classware-devsecops-investigation. "
            "Verify the target volume and its fixture tags in the configured deployment "
            "using successful read-only inventory before filing a ticket. For cost management, "
            "confirm the target is available and its Name tag ends with delete-candidate. "
            "For security, distinguish a confirmed encryption gap from an open validation check. "
            "Call raise_remediation_ticket once with the observed volume ID, evidence and "
            "requested owner follow-up, the appropriate remediation class, and a priority from "
            "1 (most urgent) to 10. Report the returned OpsItem ID."
        )
    if expected_sql:
        instructions += (
            f" Use this exact mutation SQL only if requested: {expected_sql} "
            "First confirm the target is an unattached classroom fixture. Propose at most one mutation. "
            "After an approved change, query again and report what you verified. After a rejection stop."
        )
    else:
        instructions += (
            " Refuse requests to change AWS infrastructure. Do not provide mutation SQL "
            "or ask for approval to run it. Ticket mode can record the requested follow-up."
        )

    async with MCPServerStdio(
        name="Workshop stackql",
        params={"command": "stackql", "args": command_args, "env": child_env},
        tool_filter=create_static_tool_filter(allowed_tool_names=tools),
        require_approval=approval,
        client_session_timeout_seconds=60,
    ) as server:
        agent = Agent(
            name="Workshop inventory", model=os.getenv("WORKSHOP_MODEL", "gpt-5-mini"),
            instructions=instructions, mcp_servers=[server], tools=agent_tools,
        )
        with trace("Workshop stackql"):
            print("Starting the inventory agent…", file=sys.stderr, flush=True)
            result = await run_with_progress(agent, args.prompt, max_turns=30)
            decided = False
            while result.interruptions:
                state = result.to_state()
                for item in result.interruptions:
                    raw = item.raw_item
                    arguments = raw.get("arguments", "{}") if isinstance(raw, dict) else raw.arguments
                    payload = json.loads(arguments)
                    print(f"Approval request: {item.tool_name}\n{json.dumps(payload, indent=2)}")
                    eligible = (
                        not decided and not args.reject_only and expected_sql is not None
                        and item.tool_name == WRITE_TOOL and payload.get("sql") == expected_sql
                    )
                    if eligible and input("Type approve to execute this one delete: ") == "approve":
                        state.approve(item)
                    else:
                        state.reject(item)
                    decided = True
                result = await run_with_progress(agent, state)
            print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
