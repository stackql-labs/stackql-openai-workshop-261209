import asyncio
import json
import re
import sys
from pathlib import Path
from typing import Literal

from agents import function_tool


def remediation_ticket_tool(region, env_file, credentials):
    ticket_id = None
    submission = asyncio.Lock()

    @function_tool(failure_error_function=None)
    async def raise_remediation_ticket(
        volume_id: str,
        justification: str,
        priority: int,
        remediation_class: Literal["security", "cost_management", "technical_debt"],
    ) -> str:
        """File one OpsCenter follow-up ticket for an EBS volume observed in inventory."""
        nonlocal ticket_id

        import boto3
        import yaml

        if not re.fullmatch(r"vol-[0-9a-f]+", volume_id) or not re.fullmatch(r"[a-z0-9-]+", region):
            raise ValueError("Provide a valid EBS volume ID and AWS region.")
        if not 1 <= len(justification.strip()) <= 1024 or not 1 <= priority <= 10:
            raise ValueError("Provide a justification of up to 1024 characters and a priority from 1 to 10.")

        volume_filter = json.dumps([{"Name": "volume-id", "Value": [volume_id]}])
        query = (
            "SELECT volume_id, state, size, volume_type, encrypted, tags "
            f"FROM aws.ec2.volumes WHERE region = '{region}' AND filter = '{volume_filter}';"
        )

        def create_ticket():
            values = yaml.safe_load(Path(env_file).read_text()) if env_file else credentials
            session = boto3.Session(
                aws_access_key_id=values["AWS_ACCESS_KEY_ID"],
                aws_secret_access_key=values["AWS_SECRET_ACCESS_KEY"],
                aws_session_token=values.get("AWS_SESSION_TOKEN"),
                region_name=region,
            )
            caller = session.client("sts").get_caller_identity()
            account = caller["Account"]
            partition = caller["Arn"].split(":")[1]
            resource = f"arn:{partition}:ec2:{region}:{account}:volume/{volume_id}"
            request = {
                "query": query,
                "justification": justification.strip(),
                "priority": priority,
                "remediation_class": remediation_class,
                "target": {"account_id": account, "region": region, "resource_arn": resource},
            }
            proposal_summary = (
                f"Evidence query: {query}\n"
                "Full ticket evidence: Overview → Operational data → RemediationRequest.\n\n"
            )
            response = session.client("ssm").create_ops_item(
                Title=f"EBS follow-up for {volume_id}",
                Description=proposal_summary + justification.strip()[:1024 - len(proposal_summary)],
                Source="stackql workshop",
                OperationalData={
                    "RemediationRequest": {"Value": json.dumps(request), "Type": "SearchableString"},
                },
            )
            return response["OpsItemId"]

        async with submission:
            if ticket_id is None:
                ticket_id = await asyncio.to_thread(create_ticket)
                print(f"Created OpsCenter ticket {ticket_id}", file=sys.stderr, flush=True)
            return ticket_id

    return raise_remediation_ticket
