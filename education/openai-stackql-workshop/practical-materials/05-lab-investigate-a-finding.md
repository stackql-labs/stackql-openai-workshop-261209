# Lab 2 · FinOps storage investigation

**Student exercise**

Use the target AWS account and your assigned region and deployment. Run commands from the repository root. Use the [FinOps inventory](classroom-inventory.md#finops-inventory) to verify the agent’s results. Ask the instructor for the regional rate and currency for each volume type you price. The student AWS identity needs `ssm:CreateOpsItem` to file the ticket and `ssm:DescribeOpsItems` and `ssm:GetOpsItem` to verify it in OpsCenter.

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py "List the FinOps volumes for the configured deployment. Report their IDs, state, size, type, and fixture tags."
```

1. **Inventory.** Which volumes are in scope? Record their IDs, states, types, provisioned GiB, and tags that identify the candidate and control. Verify one row against the collection query.
2. **Triage.** Which volume should the owner review first? Explain how its state and fixture tags affect your recommendation. How would your answer change if it were in use?
3. **Estimate.** What is the monthly storage estimate for the review candidate, the control, and the pair together? Show the rate, currency, and arithmetic. If pricing is unavailable, report the formula and the missing input.
4. **Investigate.** What evidence would distinguish unused storage from a volume retained for recovery or another operational purpose? Find one additional read-only signal if available and explain what it establishes.
5. **Report.** Write a short handoff for the resource owner. Include the candidate ID, scope, estimated cost, one limitation, and the decision you need from the owner.
6. **File and verify.** File one `cost_management` OpsItem for the verified candidate using the prompt below. Record the ID, inspect the evidence and target in OpsCenter, and rerun the inventory to verify both fixtures are present. If evidence is missing, record the blocker before filing.

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py --raise-ticket "Use the FinOps fixture tags to verify the available review candidate for the configured deployment. File one cost_management OpsItem asking its owner to validate retention and review storage cost. Include the observed size, type and state and report the OpsItem ID."
```

### Extension project

Build a ranked review list of other available EBS volumes within the instructor-approved scope. Group by volume type, estimate storage cost where rates are known, and explain how retention exceptions and missing owner tags affect ranking. Present the top three or all candidates if fewer exist.
