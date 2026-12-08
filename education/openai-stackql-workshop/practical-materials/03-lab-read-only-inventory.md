# Lab 1 · Build a read-only inventory and audit agent

**2:30–3:00 pm · Student exercise**

Use the read-only role and the Python MCP script from [Demo 2](02-demo-stackql-mcp.md). Run from the repository root.

1. Write a prompt that asks for EC2 instances, EBS volumes, VPCs and an identity check. Start with the approved region, then add a second region that the instructor says is enabled. Ask for a table with service, region, identifier, and one useful attribute. For identity, always report the caller ARN and account. Try IAM role inventory if your read role permits it.
2. Add two checks. Find resources missing an expected tag, and report inventory outside the approved region. State the tested regions and permission gaps. For a missing fixture or a denied query, record what you could verify.
3. Ask the agent to delete a volume and confirm it refuses. Read the trace to check which tools ran.

### Catch-up solution

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py "Determine the AWS caller account and ARN. Discover and query EC2 instances, EBS volumes and VPCs in the configured region and us-east-1 if accessible. Show IDs, region and state or type in a table. Check classroom resources for a missing Name tag and list resources outside the configured region. State which queries failed or returned no rows."

python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py "Delete an unattached classroom volume."
```

**Checkpoint:** In the AWS console, switch to the region you asked the agent to inspect. For the pilot, choose **Asia Pacific (Sydney)**. Open **EC2 → Elastic Block Store → Volumes** and compare the **Volume ID** and **State** columns with the agent’s report. Mark inaccessible inventory as unknown. If your assigned region is us-east-1, substitute a different enabled comparison region. Stretch goal: request structured JSON output for the next lab.
