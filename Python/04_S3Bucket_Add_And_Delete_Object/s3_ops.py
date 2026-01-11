import os
import random

import boto3

s3 = boto3.client("s3")


name_of_file = "dummy.txt"

print("Connecting to Aws ....")

name_of_bucket = "devops-lab"+str(random.randrange(1,1000))

print(f"Creating bucket: {name_of_bucket}")

resp = s3.create_bucket(Bucket=name_of_bucket)
# corrections: add try and catch.
# also open file with w mode and then read with read binary
# remove file in finally block

try:
    if resp["ResponseMetadata"]["HTTPStatusCode"] == 200:

        print("Creating dummy file")


        # This will not work because the file is not open
        # file = open("dummy.txt","w")

        # print(f"putting file into bucket: {name_of_bucket}")
        # s3.put_object(Body=file, Bucket=name_of_bucket, Key="test")

        # print("done with file upload")


        # did not work as file is open for write only
        # file upload not successful
        # with open(name_of_file,"w") as file:
        #    print(f"putting file into bucket: {name_of_bucket}")
        #    s3.put_object(Body=file, Bucket=name_of_bucket, Key="test")

        #    print("done with file upload")

        with open(name_of_file,"w") as file:
            file.write("This is a dummy file")



        with open(name_of_file,"rb") as file:
            print(f"putting file into bucket: {name_of_bucket}")
            resp = s3.put_object(Body=file, Bucket=name_of_bucket, Key="test")
            if resp["ResponseMetadata"]["HTTPStatusCode"] == 200:
                print("File uploaded successfully!")



                print("Deleting object")
                resp = s3.delete_object(Bucket=name_of_bucket, Key="test")


                if resp["ResponseMetadata"]["HTTPStatusCode"] == 204:
                    print("Deleting bucket")
                    resp = s3.delete_bucket(Bucket=name_of_bucket)

finally:
    if os.path.exists(name_of_file):
        os.remove(name_of_file)
        print("local clean up")


    print("Done !!!")
    