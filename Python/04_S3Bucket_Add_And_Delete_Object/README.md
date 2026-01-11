# S3: Create Bucket, Upload & Delete Object 🧪

**What this project does**

A sample script that demonstrates creating a new S3 bucket, uploading a small file (`dummy.txt`) to it, deleting the object, then deleting the bucket. The script performs local cleanup of the temporary file.

**Files**

- `s3_ops.py` — creates a bucket with a randomized name, uploads a dummy file, deletes the object and the bucket, and cleans up the local file.

## Requirements 🔧

- Python 3.6+
- `boto3`
- AWS credentials configured with proper S3 permissions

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

3. Configure AWS credentials (example):

install aws cli
```bash
pip install awscli
```


```bash
aws configure
# or set env vars
export AWS_ACCESS_KEY_ID=YOUR_KEY
export AWS_SECRET_ACCESS_KEY=YOUR_SECRET
export AWS_DEFAULT_REGION=us-east-1
```

## Usage 💡

Run the script:

```bash
python s3_ops.py
```

You should see output that indicates a bucket was created, a file uploaded, then the object and bucket deleted.

**Important Notes & Safety ⚠️**

- The script creates and deletes S3 buckets in your account. Double-check permissions and naming rules in your AWS region.
- Creating buckets has naming constraints and may fail if the chosen name is already taken globally.
- The script does not add error handling for all failure cases; do not run against production accounts without reviewing and adding guardrails (e.g., retries, proper exception handling, region-aware bucket creation).

---

*Author: Amaobi Obikobe*