# DevOps Learning Journey 🚀

I'm on a journey learning **DevOps**. This repository contains small practice projects that I've used to learn and experiment with common DevOps concepts and tooling.

## What I practiced ✅

- `Python/01_Monitor_Disk` — Disk usage monitoring using Python's standard library.
- `Python/02_Github_List_Repository` — Calling the GitHub API using `requests`.
- `Python/03_S3_List_Buckets` — Listing AWS S3 buckets with `boto3`.
- `Python/04_S3Bucket_Add_And_Delete_Object` — Creating buckets, uploading and deleting objects in S3 with `boto3`.

## Quick setup & run instructions 🔧

1. Create and activate a virtual environment (recommended):

```bash
python -m venv venv
source ./venv/bin/activate
```

2. Install dependencies (per-project):

```bash
# example for GitHub script
pip install requests

# example for AWS scripts
pip install boto3 awscli
```

3. Run an example:

```bash
cd Python/01_Monitor_Disk
python3 monitor.py
```


## AWS setup (for S3 projects) ☁️

Install and configure the AWS CLI, or set environment variables:

```bash
pip install awscli
aws configure
# verify
aws sts get-caller-identity
```

---

If you'd like, I can add a `requirements.txt` for each project, CLI arguments, or a simple CI workflow next. Let me know which you prefer.