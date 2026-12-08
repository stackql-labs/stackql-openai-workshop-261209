import argparse
import json
import os
import subprocess
from pathlib import Path

AWS_CREDENTIAL_VARS = ("AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN")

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
    env_vars = []
    if env_file := os.getenv("WORKSHOP_AWS_ENV"):
        if not Path(env_file).is_file():
            parser.error("WORKSHOP_AWS_ENV does not point to a file.")
        args.append("--env.file=" + env_file)
    else:
        missing = [name for name in AWS_CREDENTIAL_VARS[:2] if not os.getenv(name)]
        if missing:
            parser.error("Export AWS credentials in this terminal or set WORKSHOP_AWS_ENV. Missing: " + ", ".join(missing))
        env_vars = [name for name in AWS_CREDENTIAL_VARS if os.getenv(name)]
    return subprocess.call([
        "codex",
        "-c", 'mcp_servers.workshop_stackql.command="stackql"',
        "-c", "mcp_servers.workshop_stackql.args=" + json.dumps(args, ensure_ascii=False),
        "-c", "mcp_servers.workshop_stackql.env_vars=" + json.dumps(env_vars),
        "-c", "mcp_servers.workshop_stackql.enabled_tools=" + json.dumps(READ_TOOLS),
    ])


if __name__ == "__main__":
    raise SystemExit(main())
