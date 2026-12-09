# Lab 3 · SecOps encryption investigation

**Student exercise**

Use the target AWS account and your assigned region and deployment. Run commands from the repository root. Use the [encryption inventory](classroom-inventory.md#devsecops-inventory) to verify the agent’s results. The student AWS identity needs `ssm:CreateOpsItem` to file the ticket and `ssm:DescribeOpsItems` and `ssm:GetOpsItem` to verify it in OpsCenter.

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py "Compare encryption on the SecOps EBS fixtures in the configured deployment. Report IDs, state, encryption values, and any query errors."
```

1. **Inventory.** Which volumes were returned? Record their IDs, types, states, and encryption values. Verify one row using the collection query.
2. **Evaluate.** Which volumes pass the encryption-at-rest check? Explain how you would classify an explicit false value, an unavailable value, and a failed query.
3. **Investigate.** Can you identify each encrypted volume’s KMS key and determine whether it meets the instructor’s policy? Discover the relevant fields and read permissions. Record the evidence you obtained and any remaining gap.
4. **Prioritize.** Pick one volume for follow-up. What should the owner check first, and why? If both fixtures are encrypted, choose a validation question such as key ownership or policy compliance.
5. **Report.** Write a short SecOps handoff that distinguishes observed facts, confirmed gaps, and open checks. Include the scope, affected ID, and an evidence query a reviewer can rerun.
6. **File and verify.** Create one `security` OpsItem for your selected volume using the prompt below. Record the ID and verify the evidence and target in OpsCenter. A passing volume can have a validation ticket that states the passing result and the open check. If the inventory fails or the target cannot be verified, record the blocker before filing.

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py --raise-ticket "Verify the SecOps EBS fixtures in the configured deployment. File one security OpsItem for a verified volume. If encryption is false, cite the confirmed gap. If both are encrypted, ask the owner to validate key ownership or policy and state that encryption passed. Report the OpsItem ID."
```

### Extension project

Compare a second instructor-approved deployment or region. Report counts of passing, failing, and unknown volumes by scope. Record denied or incomplete queries separately, and explain what your results support about overall control coverage.
