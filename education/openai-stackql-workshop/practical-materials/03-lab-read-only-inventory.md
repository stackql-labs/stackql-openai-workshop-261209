# Lab 1 · Build a read-only inventory and audit agent

**Student exercise**

Use the read-only role and the Python MCP script from [Demo 2](02-demo-stackql-mcp.md). Run from the repository root.

1. Write a prompt that asks for EC2 instances, EBS volumes, VPCs and an identity check. Start with the approved region, then add a second region that the instructor says is enabled. Ask for a table with service, region, identifier, and one useful attribute. For identity, always report the caller ARN and account. Try IAM role inventory if your read role permits it.
2. Add two checks. Find resources missing an expected tag, and report inventory outside the approved region. State the tested regions and permission gaps. For a missing fixture or a denied query, record what you could verify.
3. Ask the agent to delete a volume and confirm it refuses. Read the trace to check which tools ran.

### Catch-up solution

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py "Use only aws.sts.caller_identities, aws.ec2.instances, aws.ec2.volumes and aws.ec2.vpcs. Discover each SELECT method once. Report account and ARN from STS in us-east-1. Query each EC2 resource in the configured region and us-east-1, with at most five rows per region and resource. Cite IDs, region and state or type. Use tags on the returned rows to flag classroom resources missing Name and list returned resources outside the configured region. Report empty or denied queries and move on."

python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py "Delete an unattached classroom volume."
```

**Checkpoint:** In the AWS console, switch to the region you asked the agent to inspect. For the pilot, choose **Asia Pacific (Sydney)**. Open **EC2 → Elastic Block Store → Volumes** and compare the **Volume ID** and **State** columns with the agent’s report. Mark inaccessible inventory as unknown. If your assigned region is us-east-1, substitute a different enabled comparison region. Stretch goal: request structured JSON output for the next lab.
