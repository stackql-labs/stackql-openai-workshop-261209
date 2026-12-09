# Lab 2 · Investigate a finding

**4:00–4:30 pm · Student exercise**

Extend the Lab 1 prompt in your own workspace and keep the read role. Choose one track. Run every command from the repository root.

| Track | Starting evidence | Deliverable |
| --- | --- | --- |
| FinOps | [Classroom volume inventory](classroom-inventory.md#finops-inventory) | Identify unattached volumes, estimate monthly storage cost using the instructor-supplied regional price, and recommend an action for the disposable volume. |
| DevSecOps / CSPM | [Classroom encryption inventory](classroom-inventory.md#devsecops-inventory) | Compare encryption on both fixtures. Report actual state and recommend a response only if you find a gap. |
| SRE | Instructor-supplied service and health fixture | Identify unhealthy or stopped components, distinguish observed symptoms from hypotheses, and propose a recovery check. |
| Entitlements | Instructor-supplied IAM fixture and policy read access | Cite the principal and effective policy evidence, then recommend a least-privilege change. |

The checked-in collections seed FinOps and DevSecOps. Choose SRE or Entitlements only if the instructor supplied their fixtures and read grants. The Sydney DevSecOps pilot currently shows two encrypted volumes. Treat that as an observed result and use the FinOps disposable fixture for the approved change in Lab 3.

1. Ask the agent to discover the relevant resource and retrieve live evidence.
2. Verify one reported identifier and attribute with the collection query.
3. Record the resource ID, evidence, impact, recommended action, and a follow-up query. If the data does not show a finding, report the tested control and its result.

### Catch-up prompts

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py "Find unattached FinOps classroom volumes tagged for the configured deployment. Identify delete candidate and control. Report provisioned GiB, cost formula and the proposed action with evidence."

python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py "Find both DevSecOps EBS fixtures tagged for the configured deployment in the configured region. Report encryption status and IDs, and explain only the evidence returned."

```
