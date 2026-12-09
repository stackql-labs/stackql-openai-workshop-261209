import argparse
import asyncio
import os
import sys

from agents import Agent, Runner, trace
from agents.mcp import MCPServerStdio, create_static_tool_filter

from aws_credentials import exported_aws_credentials
from remediation_ticket import remediation_ticket_tool

READ_TOOLS = [
    "list_providers", "list_services", "list_resources", "list_methods",
    "describe_method", "validate_select_query", "run_select_query",
]

TOOL_PROGRESS = {
    "list_providers": "Checking installed providers",
    "list_services": "Looking up cloud services",
    "list_resources": "Looking up resources",
    "list_methods": "Looking up available operations",
    "describe_method": "Reading the operation schema",
    "validate_select_query": "Validating the SQL",
    "run_select_query": "Querying AWS",
    "raise_remediation_ticket": "Submitting the OpsCenter ticket",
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
    parser.add_argument("--raise-ticket", action="store_true")
    parser.add_argument("prompt")
    args = parser.parse_args()
    region = os.getenv("WORKSHOP_REGION", "ap-southeast-2")
    deployment = os.getenv("WORKSHOP_DEPLOYMENT", "pilot")
    try:
        child_env = exported_aws_credentials(os.environ)
    except ValueError as error:
        parser.error(str(error))
    command_args = ["mcp", "--mcp.server.type=stdio", '--mcp.config={"server":{"mode":"read_only"}}']
    instructions = (
        f"Use stackql in AWS region {region} and classroom deployment {deployment} by default. "
        "Discover the service, resource, and method, describe the method, validate SELECT syntax, "
        "then run the SELECT. In SQL FROM clauses use provider.service.resource, without "
        "the discovered method name. Treat query messages as evidence of failures. Cite resource IDs "
        "and distinguish missing permissions or fixtures from an empty successful result. "
        "Refuse requests to change AWS infrastructure. Do not provide mutation SQL or ask for approval to run it."
    )
    agent_tools = []
    if args.raise_ticket:
        agent_tools.append(remediation_ticket_tool(region, child_env))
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

    async with MCPServerStdio(
        name="Workshop stackql",
        params={"command": "stackql", "args": command_args, "env": child_env},
        tool_filter=create_static_tool_filter(allowed_tool_names=READ_TOOLS),
        client_session_timeout_seconds=60,
    ) as server:
        agent = Agent(
            name="Workshop inventory", model=os.getenv("WORKSHOP_MODEL", "gpt-5-mini"),
            instructions=instructions, mcp_servers=[server], tools=agent_tools,
        )
        with trace("Workshop stackql"):
            print("Starting the inventory agent…", file=sys.stderr, flush=True)
            result = await run_with_progress(agent, args.prompt, max_turns=30)
            print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
