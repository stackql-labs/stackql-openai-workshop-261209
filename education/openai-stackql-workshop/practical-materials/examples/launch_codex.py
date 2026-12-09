import argparse
import json
import os
import subprocess

from aws_credentials import exported_aws_credentials

READ_TOOLS = [
    "list_providers", "list_services", "list_resources", "list_methods",
    "describe_method", "validate_select_query", "run_select_query",
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--login", action="store_true", help="Sign in using OPENAI_API_KEY.")
    options = parser.parse_args()
    if options.login:
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            parser.error("Set OPENAI_API_KEY before signing in.")
        return subprocess.run(
            ["codex", "login", "--with-api-key"], input=key + "\n", text=True
        ).returncode

    args = ["mcp", "--mcp.server.type=stdio", '--mcp.config={"server":{"mode":"read_only"}}']
    try:
        env_vars = list(exported_aws_credentials(os.environ))
    except ValueError as error:
        parser.error(str(error))
    return subprocess.call([
        "codex",
        "-c", 'mcp_servers.workshop_stackql.command="stackql"',
        "-c", "mcp_servers.workshop_stackql.args=" + json.dumps(args, ensure_ascii=False),
        "-c", "mcp_servers.workshop_stackql.env_vars=" + json.dumps(env_vars),
        "-c", "mcp_servers.workshop_stackql.enabled_tools=" + json.dumps(READ_TOOLS),
    ])


if __name__ == "__main__":
    raise SystemExit(main())
