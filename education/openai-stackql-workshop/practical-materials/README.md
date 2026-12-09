# Practical materials

These materials are for the self-contained practical sub section of the workshop.

Students will use Codex and the OpenAI Agents SDK with StackQL to query live AWS inventory, investigate storage costs and encryption, and file OpsCenter tickets backed by evidence.

Run all shell commands from the repository root. Start with the [setup check](00-setup.md).

| Material | Checkpoint |
| --- | --- |
| [Demo 1 · Agents SDK quickstart](01-demo-agents-sdk-quickstart.md) | Agent reads a canned inventory |
| [Demo 2 · stackql MCP in Codex and Python](02-demo-stackql-mcp.md) | Live read and refused write |
| [Lab 1 · Read-only inventory and audit](03-lab-read-only-inventory.md) | Inventory and two checks |
| [Demo 3 · File a FinOps remediation ticket](04-demo-approved-finops-change.md) | Propose, submit, inspect |
| [Lab 2 · FinOps storage investigation](05-lab-investigate-a-finding.md) | Cost estimate and owner review ticket |
| [Lab 3 · SecOps encryption investigation](06-lab-approve-and-verify.md) | Encryption assessment and security ticket |

Run the demos in a rehearsal sandbox. Students use their assigned sandboxes. The [FinOps](classroom-inventory.md#finops-inventory) and [DevSecOps](classroom-inventory.md#devsecops-inventory) inventory queries list the volumes in your assigned sandbox.
