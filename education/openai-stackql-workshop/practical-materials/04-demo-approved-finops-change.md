# Demo 3 · File a FinOps review ticket

**Demonstrator**

Use the rehearsal deployment in the target AWS account and an identity with inventory read access, `ssm:CreateOpsItem`, and OpsCenter read access. Run commands from the repository root.

1. Run the [FinOps inventory](classroom-inventory.md#finops-inventory). Show the review candidate and the control, including volume IDs, states, fixture tags, and provisioned GiB.
2. Give the agent the instructor-verified regional storage rate and its currency. Show how provisioned GiB × rate per GiB-month gives an estimated monthly storage cost. Explain what owner and retention checks belong in the ticket.
3. File one OpsCenter ticket for the verified review candidate.

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py --raise-ticket "Find the available FinOps review candidate in the configured deployment. Cite the inventory evidence and file one cost_management OpsItem asking the owner to confirm retention and review the recurring storage cost. Report the OpsItem ID."
```

4. While signed in to the target AWS account, open the [OpsCenter ticket list in Sydney](https://ap-southeast-2.console.aws.amazon.com/systems-manager/opsitems?region=ap-southeast-2). If rehearsing in another region, switch to that region. Open the returned OpsItem ID and show the evidence query, justification, priority, and target under **Operational data → RemediationRequest**.
5. Rerun the inventory and show that the candidate and control are both present. The OpsItem records the handoff to the resource owner.
