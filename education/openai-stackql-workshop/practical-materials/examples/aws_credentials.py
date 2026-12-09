"""Keep the AWS session token paired with its access key."""

AWS_CREDENTIAL_VARS = ("AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN")


def normalize_aws_token(environment):
    access_key = environment.get("AWS_ACCESS_KEY_ID", "")
    if access_key.startswith("AKIA"):
        environment.pop("AWS_SESSION_TOKEN", None)
        environment.pop("AWS_SECURITY_TOKEN", None)
    if access_key.startswith("ASIA") and not environment.get("AWS_SESSION_TOKEN"):
        raise ValueError("Temporary AWS credentials require the matching AWS_SESSION_TOKEN.")


def exported_aws_credentials(environment):
    normalize_aws_token(environment)
    missing = [name for name in AWS_CREDENTIAL_VARS[:2] if not environment.get(name)]
    if missing:
        raise ValueError("Export AWS credentials in this terminal. Missing: " + ", ".join(missing))
    return {name: environment[name] for name in AWS_CREDENTIAL_VARS if environment.get(name)}
