# Demo 3 · Propose and file a FinOps change

**3:45–4:00 pm · Demonstrator**

**Before the demo.** Complete [workshop setup](00-setup.md) and sign in with a rehearsal role that has `ssm:CreateOpsItem` in the sandbox region.

1. Use a dedicated rehearsal deployment. From the repository root, use the [FinOps inventory](classroom-inventory.md#finops-inventory) with the rehearsal region and deployment tag. Put the two volume IDs on screen. Check the delete candidate is available, unattached, and tagged for the rehearsal. Confirm which volume is the control.
2. Use the Session 2 agent to report the two volumes and estimate monthly storage cost. Give it the instructor-verified price per GiB-month for the rehearsal region. Show the arithmetic and label the estimate.

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py "Find the unattached FinOps EBS fixtures tagged for the configured deployment in the configured region. Identify the delete candidate and control. Show provisioned GiB and how to calculate monthly storage cost from an instructor-supplied unit price. Propose one change without executing it."
```

3. From the repository root, use the workshop role to file the remediation ticket.

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py --raise-ticket "Verify the unattached FinOps delete candidate for the configured deployment, then file one cost management remediation ticket proposing its deletion. Include the evidence in the justification and report the OpsItem ID."
```

4. In the AWS console, open **Systems Manager → OpsCenter** in the sandbox account and region. Use an identity with OpsCenter read access to open the returned OpsItem ID. On the **Overview** tab, scroll below **OpsItem details** to **Operational data → RemediationRequest** for the query, justification, priority, remediation class, and target.
5. Run inventory again to show that both volumes remain. [Lab 3](06-lab-approve-and-verify.md) covers approval and execution.
