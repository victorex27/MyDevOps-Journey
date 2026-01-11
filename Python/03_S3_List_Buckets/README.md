# List AWS S3 Buckets ☁️

**What this project does**

This script lists all S3 buckets in your AWS account using `boto3`. It's equivalent to running `aws s3 ls` in the terminal.

**Files**

- `list_buckets.py` — connects to AWS S3 and prints all bucket names.

## Requirements 🔧

- Python 3.6+
- `boto3`
- AWS credentials configured (see below)

## Setup & Install 🛠️

1. Create and activate a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install boto3
```

3. Configure AWS credentials (one of these options):

- Using the AWS CLI:

install aws cli
```bash
pip install awscli
```

```bash
aws configure
```

- Or set environment variables:

```bash
export AWS_ACCESS_KEY_ID=YOUR_KEY
export AWS_SECRET_ACCESS_KEY=YOUR_SECRET
export AWS_DEFAULT_REGION=us-east-1
```

## Usage 💡

Run the script:

```bash
python list_buckets.py
```

You should see a list of bucket names printed to the console.

> **Warning:** Ensure the AWS credentials you use have permission to call `s3:ListBuckets`.

---

*Author: Amaobi Obikobe*