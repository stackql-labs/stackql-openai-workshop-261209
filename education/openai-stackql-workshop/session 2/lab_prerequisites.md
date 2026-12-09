# Session 2, Lab 1 prerequisites (instructor)

Lab 1 participants share one AWS access key that can reach nothing but Parameter Store under `/workshop/*`, in ap-southeast-2 and us-east-1. Each participant gets a user name, `workshop-user-<n>`, and a folder of their own, `/workshop/workshop-user-<n>/`, so nobody collides. Before the workshop you create that key, seed the folders and make the cards.

This is separate from the demo, which runs on your own keys. Its checklist is in [demo.md](demo.md).

## What you need

- Administrator credentials for the AWS account that will hold the participant parameters, as environment variables in your shell: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `AWS_SESSION_TOKEN` for temporary credentials. `seed.py` does not read `.env`. If you sign in through AWS SSO, export them from your profile:

  PowerShell:

  ```powershell
  aws configure export-credentials --profile <your profile> --format powershell | Invoke-Expression
  ```

  macOS:

  ```bash
  eval "$(aws configure export-credentials --profile <your profile> --format env)"
  ```

- StackQL 1.2.1028 or later, with the AWS provider pulled in the `session 2` folder: `stackql exec "REGISTRY PULL aws"`. `seed.py` runs StackQL from there.
- Python 3.10 or later. `seed.py` uses the standard library only.
- The AWS CLI for the IAM commands below, or the IAM console.

Run every command here from the `session 2` folder.

## 1. Create the participant key

```bash
aws iam create-user --user-name workshop-participants
aws iam put-user-policy --user-name workshop-participants --policy-name workshop-user-policy --policy-document file://instructor/workshop-user-policy.json
aws iam create-access-key --user-name workshop-participants
```

The user has no console password, so it has no console access, and `workshop-user-policy.json` is its only policy, attached inline. `create-access-key` prints the secret once: copy `AccessKeyId` and `SecretAccessKey` for the cards. Do not run it on the projector.

In the IAM console instead: create the user without console access, add `instructor/workshop-user-policy.json` as an inline policy on the JSON tab, then create an access key under Security credentials.

## 2. Seed the folders

With the administrator credentials in your shell, not the participant key:

```bash
python instructor/seed.py 30
```

Set the number to the class size, with a few spare. This creates or resets `workshop-user-1` to `workshop-user-30`: 7 parameters each, 12 StackQL statements per user. All parameters are standard tier, which costs nothing.

- Run it again to reset folders a participant has changed.
- `--first` adds users later: `python instructor/seed.py 5 --first 31` creates `workshop-user-31` to `workshop-user-35`.
- `--print` shows the statements and runs nothing.

## 3. Make the cards

One card per participant, each with:

- the participant access key ID and secret access key, the same on every card
- one user name, `workshop-user-<n>`, different on each card

Participants put all three into their `.env`, as in the Setup section of [lab.md](lab.md). Hand the cards out after the demo, at the start of Lab 1.

## 4. Check one folder with the participant key

Run the Lab 1 solution as a participant would. Variables set in the shell take precedence over `.env`, in python-dotenv and in Node's `--env-file`, so your own keys can stay in `.env`.

If your own `.env` has an `AWS_SESSION_TOKEN`, comment that line out for this check. Otherwise the script sends your session token with the participant key, and AWS rejects the pair.

PowerShell, in a new window, from `python/` with the virtual environment active:

```powershell
$env:AWS_ACCESS_KEY_ID = "<participant access key ID>"
$env:AWS_SECRET_ACCESS_KEY = "<participant secret access key>"
$env:WORKSHOP_USER = "workshop-user-1"
python solution/03_inventory_agent.py
```

macOS, in a new terminal, from `python/` with the virtual environment active:

```bash
export AWS_ACCESS_KEY_ID="<participant access key ID>"
export AWS_SECRET_ACCESS_KEY="<participant secret access key>"
export WORKSHOP_USER=workshop-user-1
python solution/03_inventory_agent.py
```

The report should match [What each folder holds](#what-each-folder-holds): 7 parameters, 2 untagged, 2 secrets in plain text and 1 outside the approved region. Put the `AWS_SESSION_TOKEN` line back in your `.env` before the demo.

## After the workshop

Later sessions use the same folders, so tear down after the last session that needs them. With the administrator credentials in your shell, and the same count and `--first` you seeded with:

```bash
python instructor/seed.py 30 --teardown
```

Then delete the participant access key:

```bash
aws iam list-access-keys --user-name workshop-participants
aws iam delete-access-key --user-name workshop-participants --access-key-id <AccessKeyId>
```

To remove the user as well, instead of keeping it for the next workshop:

```bash
aws iam delete-user-policy --user-name workshop-participants --policy-name workshop-user-policy
aws iam delete-user --user-name workshop-participants
```

## What the key can do

| Allowed under `/workshop/*` | Why |
| --- | --- |
| `GetParametersByPath`, `GetParameters`, `GetParameter`, `GetParameterHistory`, `ListTagsForResource` | Lab 1 reads |
| `PutParameter`, `AddTagsToResource`, `RemoveTagsFromResource` | Updates, for the later sessions |

Every action is limited to `/workshop/*` and to the two regions. The policy leaves out `DescribeParameters`, which cannot be limited to a path and would list every parameter name in the account, and it allows no delete.

It also denies `kms:Decrypt`. The account's default SSM key (`alias/aws/ssm`) lets any user in the account who can read a parameter decrypt it through SSM, so without the deny `WithDecryption = true` would return a SecureString in plain text. Lab 1 does not need decryption: a read without it returns the ciphertext.

## What each folder holds

| Parameter | Type | Region | Tags | Lab 1 finding |
| --- | --- | --- | --- | --- |
| `db_host` | String | ap-southeast-2 | Owner, Environment | |
| `db_password` | String | ap-southeast-2 | Owner, Environment | secret in plain text |
| `api_key` | SecureString | ap-southeast-2 | Owner, Environment | |
| `log_level` | String | ap-southeast-2 | Owner, Environment | |
| `feature_flags` | StringList | ap-southeast-2 | none | untagged |
| `payments_endpoint` | String | ap-southeast-2 | none | untagged |
| `smtp_password` | String | us-east-1 | Owner, Environment | secret in plain text, outside the approved region |

A correct report lists 7 parameters, 2 untagged, 2 secrets in plain text and 1 outside the approved region.
