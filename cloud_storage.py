import boto3
import os

# Replace with your bucket name
BUCKET_NAME = "privacy-project-accident-images"

s3 = boto3.client(
    "s3",
    region_name="eu-north-1",
    aws_access_key_id="your_aws_access_key_id",
    aws_secret_access_key="your_aws_secret_access_key"
)

def upload_file_to_s3(local_path, s3_key):
    try:
        s3.upload_file(local_path, BUCKET_NAME, s3_key)
        print(f"Uploaded {s3_key} to S3 successfully!")
    except Exception as e:
        print("S3 Upload Failed:", e)

def get_s3_file_url(s3_key):
    return f"https://{BUCKET_NAME}.s3.amazonaws.com/{s3_key}"
