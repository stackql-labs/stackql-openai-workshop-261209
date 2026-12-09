# Classroom inventory

From the repository root, run these queries in the authenticated stackql shell. For the FinOps and SecOps exercises, use credentials for the target AWS account and the assigned region and deployment tag.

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

The Sydney pilot has two available 1 GiB `gp2` volumes named with the suffixes `delete-candidate` and `compare-candidate`, plus one available 1 GiB `gp3` volume in the same collection. Use the `delete-candidate` as the ticket target and the `compare-candidate` as the control.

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

The Sydney pilot has two available 1 GiB `gp3` volumes. Compare their `encrypted` values. Both returned `true` in the rehearsal check.
