"""Preview or delete workshop tickets in AWS Systems Manager OpsCenter."""

import argparse
import os
import sys

import boto3
from botocore.exceptions import BotoCoreError, ClientError

from aws_credentials import normalize_aws_token


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--region", default=os.getenv("WORKSHOP_REGION", "ap-southeast-2"))
    parser.add_argument("--all-sources", action="store_true", help="Include every OpsItem source.")
    parser.add_argument("--apply", action="store_true", help="Permanently delete the listed OpsItems.")
    args = parser.parse_args()

    try:
        normalize_aws_token(os.environ)
    except ValueError as error:
        parser.error(str(error))

    session = boto3.Session(region_name=args.region)
    try:
        account = session.client("sts").get_caller_identity()["Account"]
        ssm = session.client("ssm")
        filters = {"OpsItemFilters": [
            {"Key": "Source", "Values": ["stackql workshop"], "Operator": "Equal"},
        ]} if not args.all_sources else {}
        pages = ssm.get_paginator("describe_ops_items").paginate(**filters)
        items = {
            item["OpsItemId"]: item
            for page in pages
            for item in page["OpsItemSummaries"]
            if item.get("AccountId", account) == account
        }
    except (BotoCoreError, ClientError) as error:
        print(f"Could not list OpsItems: {error}", file=sys.stderr)
        return 1

    scope = "all sources" if args.all_sources else "stackql workshop"
    print(f"{account} / {args.region} / {scope}: {len(items)} matching OpsItems")
    for item_id, item in items.items():
        print(f"{item_id}\t{item.get('Status', '')}\t{item.get('Title', '')}")

    if not args.apply or not items:
        return 0

    deleted = 0
    for item_id in items:
        try:
            ssm.delete_ops_item(OpsItemId=item_id)
        except (BotoCoreError, ClientError) as error:
            print(f"Could not delete {item_id}: {error}", file=sys.stderr)
        else:
            deleted += 1
    print(f"AWS accepted {deleted} of {len(items)} deletion requests.")
    return int(deleted != len(items))


if __name__ == "__main__":
    raise SystemExit(main())
