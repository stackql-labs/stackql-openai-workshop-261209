# Setup check · Python, Codex, stackql and AWS

Run all command blocks from the repository root.

## Install the workshop tools

1. **stackql.** Install `stackql` [from the official site](https://stackql.io/installing-stackql).
2. **Python.** Install Python 3.13 using the official instructions for your
   platform.
   [Python downloads](https://www.python.org/downloads/).
3. **Codex CLI.** Use the official Codex CLI installer for your platform.
   [Codex CLI installation](https://github.com/openai/codex#installing-and-running-codex-cli)

If your workshop workspace already has these tools, start at **Verify the tools and install the SDK**.

## Verify the tools and install the SDK

If you use a Python version manager, select Python 3.13 before creating the virtual environment.

```bash
stackql --version
codex --version
python --version
```

Expect Python 3.13.x. Make Python 3.13 available on PATH as
`python`. If an existing `.venv` uses an older interpreter, rename it before
creating a new one.

```bash
python -m venv .venv
```

Activate the environment with the command for your terminal.

| Terminal | Command |
| --- | --- |
| PowerShell | `.venv\Scripts\Activate.ps1` |
| Command Prompt | `.venv\Scripts\activate.bat` |
| Bash or Zsh | `source .venv/bin/activate` |

```bash
python -m pip install -r education/openai-stackql-workshop/practical-materials/examples/requirements.txt

python -c "from agents import Agent, Runner; from agents.mcp import MCPServerStdio"
```

Let us now check `stackql` itself and also access to `aws`, kick off a shell session (ctrl + C to exit) with `stackql shell`.  Then, type the following semicolon delimited commands:

```sql

registry pull aws v26.08.00444;

show providers;

show services in aws like 's3%';

show resources in aws.s3 like 'bucket%';

describe aws.s3.buckets;

select name, creation_date, region from aws.s3.buckets where region = 'ap-southeast-2';


```

Run this smoke test before continuing. It starts the same read-only stackql MCP
server that Demo 2 uses.

```bash
python education/openai-stackql-workshop/practical-materials/examples/check_mcp.py
```

If the check fails, run `command -v stackql` and confirm the workshop binary is
first on PATH.

## Authenticate

Check that your OpenAI API key is available in this terminal.

```bash
python -c "import os; print('OPENAI_API_KEY is set') if os.getenv('OPENAI_API_KEY') else exit('OPENAI_API_KEY is missing')"
```

If it is missing, set `OPENAI_API_KEY` in your environment and run the check again.

Sign Codex in with the same key for Demo 2.

```bash
python education/openai-stackql-workshop/practical-materials/examples/launch_codex.py --login
```

Complete [Demo 1](01-demo-agents-sdk-quickstart.md) for the API and model smoke test. Before Demo 2, sign in to your AWS access portal and store credentials as detailed in [the sso doc](sso.md). For example, under **Access keys**, copy **Set AWS environment variables** into this terminal. If your instructor supplied a separate AWS env file instead, export its path as WORKSHOP_AWS_ENV. It must contain only AWS credentials for your sandbox. Fresh credentials are required when they expire.

```bash
stackql exec "REGISTRY PULL aws v26.08.00444;"

stackql exec "SHOW PROVIDERS;"
```

The examples default to region `ap-southeast-2` and deployment `pilot`. For a different sandbox, set `WORKSHOP_REGION` and `WORKSHOP_DEPLOYMENT` in your environment. If AWS is absent
from the provider list, install it with `stackql exec "REGISTRY PULL aws v26.08.00444;"`.

Run the identity check using the same credentials you will give the MCP server.
If you use an AWS credentials file, add `--env.file="path/to/credentials.yaml"` after `stackql`.

```bash
stackql exec "SELECT account, arn FROM aws.sts.caller_identities WHERE region = 'us-east-1';"
```

Verify the expected account and role before moving on. The AWS portal credentials let new CLI and MCP processes authenticate. Native stackql interactive sign-in is scoped to its own shell.
