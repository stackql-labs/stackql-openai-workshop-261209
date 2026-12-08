# Lab 3 · Approve and verify one change

**4:30–4:45 pm · Student exercise**

Use the agent from [Demo 2](02-demo-stackql-mcp.md). The live exercise uses the disposable FinOps EBS volume. The instructor supplies a write-role credential file and the exact allowed volume ID for your sandbox. That role must allow the reads used for verification and scope ec2:DeleteVolume to the designated fixture. The WorkshopAudit-pilot role can read inventory and file OpsItems.

1. Run the [FinOps inventory](classroom-inventory.md#finops-inventory) in your own sandbox and deployment. Record the delete candidate and the control. Check your designated candidate is available and unattached.

2. From the repository root, verify the account and write role. Replace `write-credentials.yaml` with the credential file path supplied by the instructor. Replace `vol-ID` with your assigned volume ID in the commands below.

```text
stackql --env.file="write-credentials.yaml" exec "SELECT account, arn FROM aws.sts.caller_identities WHERE region = 'us-east-1';"
```

3. Try a rejection first. Verify the candidate is still visible.

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py --approve-delete --write-env "write-credentials.yaml" --volume-id vol-ID --reject-only "Propose deleting the designated unattached FinOps classroom volume. Stop after the decision."
```

4. Run again without --reject-only. Compare the displayed SQL with your recorded ID and region. If it matches, type **approve**. Any other response rejects the proposal.

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py --approve-delete --write-env "write-credentials.yaml" --volume-id vol-ID "Verify the designated FinOps volume is unattached, propose its deletion, and verify the result with SELECT."
```

5. Use your original read-only inventory query. Verify the candidate is absent and the control still exists. If status is deleting, wait for it to disappear before claiming success. Report the proposed SQL, approval decision and before-and-after evidence.

If you were given read-only access only, complete the proposal from Lab 2 and inspect the instructor's recorded approval and verification trace. The SDK gates the write tool, the exercise checks its exact SQL, and IAM scopes the live action.
