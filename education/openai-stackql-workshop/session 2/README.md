# Session 2: StackQL MCP, then Lab 1

In Session 1 every tool was a function you wrote around one public API. This session replaces hand-written tools with the StackQL MCP server, which brings its own tools and exposes AWS APIs as SQL tables.

The session has two parts, in this order. They use different AWS credentials and reach different parts of AWS.

| | Demo | Lab 1 |
| --- | --- | --- |
| Who runs it | The instructor, on the projector. Participants watch. | Each participant, on their own machine. |
| AWS credentials | The instructor's own keys | The workshop key on your card, shared by all participants |
| What it reaches | EC2 in ap-southeast-2, in the instructor's account | Your own folder in Parameter Store, `/workshop/<your user name>`, in ap-southeast-2 and us-east-1, and nothing else |
| Python | `01_connect.py`, `02_read_only.py` | `03_inventory_agent.py` |
| TypeScript | `01-connect.ts`, `02-read-only.ts` | `03-inventory-agent.ts` |
| Other files | `.codex/config.toml` | `instructions/inventory.md` |
| Instructions | [demo.md](demo.md) | [lab.md](lab.md) |

Participants: watch the demo, then start at [lab.md](lab.md). Do not run the demo scripts: your workshop key cannot reach EC2, so they only return access errors.

Instructor: before the workshop, create the participant key and seed the Parameter Store folders, as in [lab_prerequisites.md](lab_prerequisites.md). The demo has its own checklist at the top of [demo.md](demo.md).

## What is in this folder

| Path | What it holds |
| --- | --- |
| `python/`, `node/` | The demo and lab scripts. Both languages do the same thing step for step. |
| `instructions/` | The Lab 1 agent instructions you edit, `inventory.md`, and the solution, `inventory.solution.md` |
| `.codex/config.toml` | The StackQL server for Codex, demo step 1 only |
| `instructor/` | The participant key's IAM policy and the script that seeds the Parameter Store folders. Instructor only. |
| `.env.example` | The template for `.env`, which holds your keys. `.env` is git-ignored. |
| `logs/`, `python/traces/`, `node/traces/` | Written when you run a script: the server's audit log and the run traces. Git-ignored. |

## Next

Session 3 builds on your Lab 1 instructions. Finish Lab 1, or copy the solution as described at the end of [lab.md](lab.md), before Session 3 starts.
