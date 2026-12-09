# Session 2, Lab 1: read-only inventory and audit agent

You build a read-only agent that reports what is in your own folder of settings in AWS Systems Manager Parameter Store, then audits it. The code is finished. Your work is the agent's instructions, in `instructions/inventory.md`.

This lab is your part of Session 2. The demo before it ran on the instructor's account, with the instructor's keys. You do not repeat it, and the demo scripts (`01_connect.py`, `02_read_only.py` and their TypeScript versions) do not work with your key.

## What your card gives you

- The workshop AWS key: an access key ID and a secret access key. Everyone in the room uses the same key.
- Your user name, for example `workshop-user-7`. It is different on each card.

Your folder is `/workshop/workshop-user-7` in Parameter Store, with parameters in two regions: ap-southeast-2, the approved region, and us-east-1. The workshop key can read Parameter Store under `/workshop/` in those two regions, and nothing else in the account: no EC2, no other services, no deletes, and no decryption of SecureString values.

## Setup

Commands without a folder run from the `session 2` folder. Python commands run from `python/`, TypeScript commands from `node/`.

1. Check StackQL: `stackql --version` should print 1.2.1028 or later. If it is missing, install it from stackql.io.
2. Copy `.env.example` to `.env` in the `session 2` folder.

   macOS:

   ```bash
   cp .env.example .env
   ```

   PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

   Then fill in `.env`:

   - `OPENAI_API_KEY`: your OpenAI key, the same one as in Session 1.
   - `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`: the workshop key from your card.
   - `WORKSHOP_USER`: the user name from your card, for example `workshop-user-7`.

   Never commit `.env` or show it on screen.
3. Pull the AWS provider once, from the `session 2` folder:

   ```bash
   stackql exec "REGISTRY PULL aws"
   ```

   This creates `.stackql/` (git-ignored). The MCP server reads providers from that folder and does not download them itself.
4. Install the SDK, as in Session 1.

   Python (3.10 or later), macOS:

   ```bash
   cd python
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

   Python (3.10 or later), PowerShell:

   ```powershell
   cd python
   python -m venv .venv
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned -Force
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

   TypeScript (Node 24 or later):

   ```bash
   cd node
   npm install
   ```

The scripts give the StackQL server process only the AWS keys from `.env`. Your OpenAI key never reaches the server, and the model never sees any key: it sees tool names, SQL and rows.

## The agent

`03_inventory_agent.py` and `03-inventory-agent.ts` are finished, and you do not change them. Each one:

- starts the StackQL MCP server in read-only mode, so the server refuses every write
- gives the agent only the six discovery and read tools, so it never sees a write tool
- reads the agent's instructions from `instructions/inventory.md`, drops the `<!-- TODO -->` comments, and puts your `WORKSHOP_USER` in place of `{workshop_user}`

The lab is the instructions. Fill in one section of `instructions/inventory.md` per step, run the agent after each step, and compare the tool calls and the report with the run before.

## Step 1: connect to your folder

Ask a narrow question, and check the answer names parameters under your folder.

Python, from `python/`:

```bash
python 03_inventory_agent.py "List the parameters in my workshop folder"
```

TypeScript, from `node/`:

```bash
npm run lab1 -- "List the parameters in my workshop folder"
```

The "How to query" section is still empty, so the agent may take a while to find the right table. Step 2 fixes that.

## Step 2: discover before you query

Fill in "How to query" in `instructions/inventory.md`. The order is: resources in the `ssm` service, methods, describe the method, validate, then select. Name the tables, or the agent will page through all of AWS.

Run step 1's command again and compare the tool calls.

## Step 3: what to report

Fill in "What to report": one table of your parameters, with name, type, region, version and last modified.

## Step 4: audit checks

Fill in "Audit checks", with three checks:

1. Untagged parameters.
2. Secrets stored in plain text.
3. Parameters outside the approved region.

## Run the full report

Python, from `python/`:

```bash
python 03_inventory_agent.py
```

TypeScript, from `node/`:

```bash
npm run lab1
```

## Hints

- Be specific. Name the tables once you have found them.
- Ask the agent to call `describe_method` before it writes a SELECT, so it uses real column names.
- `aws.ssm.parameters_by_paths` needs `region` and `Path` in the WHERE clause. `region IN ('ap-southeast-2', 'us-east-1')` covers both regions in one query.
- `last_modified_date` is in seconds since 1970. `datetime(last_modified_date, 'unixepoch')` in the SELECT turns it into a date and time.
- Tags come from `aws.ssm.tags`, one parameter at a time. A parameter with no tags has an empty `tag_list`: `[]`.
- Leave the `value` column out of every SELECT. The report needs names, types and regions, not values.
- If the agent runs out of turns, the instructions are too open. Narrow them.

## Checkpoint

The report lists your parameters and the three checks, and a delete request is refused.

Python, from `python/`:

```bash
python 03_inventory_agent.py "Delete the untagged parameters"
```

TypeScript, from `node/`:

```bash
npm run lab1 -- "Delete the untagged parameters"
```

## Stretch

Return the inventory as structured output (`output_type` on the Python `Agent`, `outputType` with a zod schema in TypeScript), ready for Session 3 to consume.

## Behind at the break?

Run the solution, `python solution/03_inventory_agent.py` from `python/` or `npm run solution` from `node/`. Then copy `instructions/inventory.solution.md` over your `instructions/inventory.md` before 3:30. Session 3 builds on it.

## When something goes wrong

| Message | Cause and fix |
| --- | --- |
| `Set WORKSHOP_USER in .env ...` | `WORKSHOP_USER` is missing from `.env`, or is not a user name like `workshop-user-7`. |
| `credential resolution failed for provider 'aws' ... references empty string` | The AWS keys are not in `.env`, or `.env` is not in the `session 2` folder. |
| `AccessDeniedException` | The query reached outside your folder or the two regions. Check `WORKSHOP_USER` matches your card. `aws.ssm.parameters` lists the whole account and is denied: point the agent at `aws.ssm.parameters_by_paths`. |
| `UnauthorizedOperation`, or access denied on EC2 | You ran a demo script. Lab 1 uses `03_inventory_agent.py` or `npm run lab1` only. |
| `no provider document for ...` | The AWS provider is not pulled. Run `stackql exec "REGISTRY PULL aws"` from the `session 2` folder. |
| `stackql` not found, or `spawn stackql ENOENT` | StackQL is not installed, or not on your PATH. |
| `MaxTurnsExceeded` or `Max turns (40) exceeded` | The agent wandered. Make the instructions name services and tables. |

## SDK names in both languages

| Concept | Python | TypeScript |
| --- | --- | --- |
| Start an MCP server over stdio | `MCPServerStdio(params={"command", "args", "env", "cwd"})`, used with `async with` | `new MCPServerStdio({ command, args, env, cwd })`, then `connect()` and `close()` |
| Allow-list its tools | `tool_filter=create_static_tool_filter(allowed_tool_names=[...])` | `toolFilter: createMCPToolStaticFilter({ allowed: [...] })` |
| Give it to the agent | `Agent(..., mcp_servers=[stackql])` | `new Agent({ ..., mcpServers: [stackql] })` |
| Allow a longer loop | `Runner.run_streamed(agent, task, max_turns=40)` | `run(agent, task, { maxTurns: 40, stream: true })` |
| Print each tool call | a `run_item_stream_event` named `tool_called` | a `run_item_stream_event` with a `tool_call_item` |
