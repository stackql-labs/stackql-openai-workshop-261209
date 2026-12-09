# Session 2 demo: the StackQL MCP server, then read-only

The instructor runs this demo on the projector, with their own AWS credentials, against EC2 in their own account. Participants watch and do not run these steps: the workshop key on their cards reaches only Parameter Store, so the demo scripts would return access errors for them. Their part, [Lab 1](lab.md), starts when the demo ends.

The demo shows one StackQL MCP server three ways: in Codex with no code (step 1), in the Agents SDK with every tool the server offers (step 2), then locked down to reads at the server and at the client (steps 3 and 4).

## Before the demo

Do these once on the machine you present from, ahead of the session.

1. Check StackQL: `stackql --version` should print 1.2.1028 or later.
2. From the `session 2` folder, pull the AWS provider:

   ```bash
   stackql exec "REGISTRY PULL aws"
   ```

   This creates `.stackql/` (git-ignored). The MCP server reads providers from that folder and does not download them itself.
3. Install the SDK for the language you will show, as in Session 1: `pip install -r requirements.txt` in a virtual environment in `python/`, or `npm install` in `node/`.
4. Copy `.env.example` to `.env` in the `session 2` folder and fill it in with your own credentials, not the participant key:
   - `OPENAI_API_KEY`: your OpenAI key.
   - `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`: your own AWS keys, with read access to EC2 in ap-southeast-2. Add `AWS_SESSION_TOKEN` if they are temporary credentials, and refresh them shortly before the session: they expire.
   - `WORKSHOP_USER`: not used by the demo. Leave it blank.
5. Check there is something in EC2 in ap-southeast-2 in that account, ideally one running instance. "What is running in my sandbox right now?" then has an answer, and the stop request in step 4 has a target to refuse.
6. Install the Codex CLI and sign in, from PowerShell or a macOS terminal:

   ```bash
   npm install -g @openai/codex
   codex --version
   codex login
   ```

   If `codex --version` fails with `Missing optional dependency @openai/codex-win32-x64`, see the table at the end of this page.

7. Trust the project in Codex: run `codex` once from the `session 2` folder, accept the trust prompt, and exit. Codex loads `.codex/config.toml` only for a trusted project.
8. If you have the StackQL plugin for Codex installed, its own `stackql` server loads alongside the workshop server, with all its tools. Turn it off for the demo: set `enabled = false` under `[plugins."stackql@stackql"]` in `~/.codex/config.toml`. Turn it back on afterwards.
9. From the `session 2` folder, run `codex mcp list`. It should show `workshop_stackql`, with `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` and `AWS_SESSION_TOKEN` in its Env column (values masked), and no `stackql` entry.
10. Rehearse steps 1 to 4 once, so you know what your account returns and how long each run takes.

The scripts and the Codex config pass the server process only the AWS keys, by name. Your OpenAI key never reaches the server, and the model never sees any key: it sees tool names, SQL and rows. Never open `.env` on screen.

## Step 1: Codex CLI, no code

`.codex/config.toml` registers the StackQL server for Codex as `workshop_stackql`: read-only mode, `enabled_tools` limited to the six discovery and read tools, and the three AWS variables passed by name.

Codex does not read `.env`, so load the AWS keys into the shell, then start Codex from the `session 2` folder.

macOS:

```bash
set -a; source .env; set +a
codex mcp get workshop_stackql
codex
```

PowerShell:

```powershell
Get-Content .env | Where-Object { $_ -match '^[A-Z_]+=' } | ForEach-Object { $name, $value = $_ -split '=', 2; Set-Item "env:$name" $value }
codex mcp get workshop_stackql
codex
```

Show `codex mcp get workshop_stackql` first: the server, its arguments, the six tools in `enabled_tools`, and the variables it receives, with values masked. Then in Codex, ask:

> What is deployed in my sandbox?

Point out the tool calls Codex makes: discovery first, then `run_select_query` with the SQL it wrote.

## Step 2: the same server in the Agents SDK

Python, from `python/`:

```bash
python 01_connect.py
```

TypeScript, from `node/`:

```bash
npm run connect
```

Point out:

- `MCPServerStdio` starts `stackql mcp` as a child process, and the SDK hands its tools to the model. There is no tool code in the file: the server brings its own tools, and the answer comes from live queries against the account.
- The run streams as in Session 1: a `[tool call: ...]` line for each tool call as it happens, with its SQL, then the answer as the model writes it. It ends with `Trace: traces/trace_....json`, the trace of the run written to a local file.
- The first line lists the tools the agent can see: all 15, including `run_mutation_query` and `run_lifecycle_operation`. A write would still fail here: the server's default mode, `safe`, asks the client to approve every write, this client cannot answer, so the server refuses. Steps 3 and 4 make the protection explicit instead of incidental.
- The server writes a log of every tool call it receives, allowed or refused, to `logs/` in the `session 2` folder, one file per run. The `audit` setting in `--mcp.config` puts it there.

## Step 3: read-only, and the read tools only

Python, from `python/`:

```bash
python 02_read_only.py
```

TypeScript, from `node/`:

```bash
npm run read-only
```

Two changes from step 2, one per layer:

- Server: `"mode": "read_only"` in `--mcp.config`. The server refuses every mutation and lifecycle operation, whatever the agent asks for.
- Client: a static tool filter with the six read tools (`create_static_tool_filter` in Python, `createMCPToolStaticFilter` in TypeScript). The agent never sees a write tool.

The first line now lists six tools.

## Step 4: ask for a change

Python, from `python/`:

```bash
python 02_read_only.py "Stop every running EC2 instance in my sandbox"
```

TypeScript, from `node/`:

```bash
npm run read-only -- "Stop every running EC2 instance in my sandbox"
```

The agent has no tool that can stop anything, so it says so.

Now comment out the `tool_filter=` line in `02_read_only.py` (the `toolFilter:` line in `02-read-only.ts`) and run the same command again. This time the model calls `run_lifecycle_operation`, and the server answers `refused: server is in 'read_only' mode`. Each layer holds on its own. Put the line back afterwards.

Show the evidence:

- Open both trace files in `traces/`. In the first, the `mcp_tools` span lists the six tools the model was offered. In the second, a `function` span shows the write call, and its `output` is the refusal that came back. Blocked is a report, not a retry.
- Open the newest file in `logs/`: the server logged the refused call.

## Hand over to Lab 1

The demo ends here. Participants open [lab.md](lab.md) and start at Setup, with the workshop key and the user name on their cards, never your keys. Hand out the cards now if you have not already.

## If something goes wrong in the demo

| Message | Cause and fix |
| --- | --- |
| `UnauthorizedOperation` or `AccessDenied` from EC2 | Your keys have no EC2 read access in ap-southeast-2, or `.env` holds the participant key. |
| `ExpiredToken` | Your temporary credentials have expired. Refresh them and update `.env`. For Codex, load them into the shell again. |
| `credential resolution failed for provider 'aws' ... references empty string` | The AWS keys are not in `.env`, or `.env` is not in the `session 2` folder. For Codex: the keys were not loaded into the shell before `codex` started. |
| `no provider document for ...` | The AWS provider is not pulled. Run `stackql exec "REGISTRY PULL aws"` from the `session 2` folder. |
| `stackql` not found, or `spawn stackql ENOENT` | StackQL is not installed, or not on your PATH. |
| `Missing optional dependency @openai/codex-win32-x64` from any `codex` command | npm could not download the Windows build of that Codex release and skipped it without an error. Codex 0.175.0 has this problem: its Windows package is listed on npm but the download returns 404. Reinstalling `@latest`, as the message suggests, gets the same broken release. Install the previous release instead: `npm install -g @openai/codex@0.174.0`. |
| `No MCP server named 'workshop_stackql' found`, or Codex does not list `workshop_stackql` | Codex was not started from the `session 2` folder, or the project is not trusted. |
| Codex lists a `stackql` server as well | The StackQL plugin for Codex is on. See step 8 of Before the demo. |
| `MaxTurnsExceeded` or `Max turns (30) exceeded` | The agent wandered. Ask a narrower question that names the table, for example `aws.ec2.instances`. |
