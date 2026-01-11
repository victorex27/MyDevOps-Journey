import boto3

# 1. Create the Client
# This is the "connector" object that talks to AWS S3.
s3 = boto3.client("s3")


print("Connecting to Aws ....")

# 2. Call the API
# This is equivalent to running "aws s3 ls" in the terminal

response = s3.list_buckets()


# 3. Parse the Response
print("--- Existing Buckets ---")

for bucket in response["Buckets"]:
    print(f"{bucket['Name']}")

print("\nDone!")