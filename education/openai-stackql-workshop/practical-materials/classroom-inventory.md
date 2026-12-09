# Classroom inventory

From the repository root, run these queries in the authenticated stackql shell. For the FinOps and SecOps exercises, use the Ryuk credentials and the assigned region and deployment tag.

## FinOps inventory

```sql
SELECT volume_id, state, size, volume_type, encrypted, tags
FROM aws.ec2.volumes
WHERE region = 'ap-southeast-2'
  AND filter = '[
    {"Name": "tag:classware", "Value": ["classware-finops-investigation"]},
    {"Name": "tag:deployment", "Value": ["pilot"]}
  ]';
```

The pilot inventory should show the two `gp2` volumes before remediation.

## DevSecOps inventory

```sql
SELECT volume_id, state, size, volume_type, encrypted, tags
FROM aws.ec2.volumes
WHERE region = 'ap-southeast-2'
  AND filter = '[
    {"Name": "tag:classware", "Value": ["classware-devsecops-investigation"]},
    {"Name": "tag:deployment", "Value": ["pilot"]}
  ]';
```

The pilot inventory should show two `gp3` volumes. Compare their `encrypted` values.
