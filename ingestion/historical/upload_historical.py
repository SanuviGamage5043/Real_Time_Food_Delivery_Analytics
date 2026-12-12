
import boto3
from botocore.exceptions import ClientError

BUCKET_NAME = "foodflow-data-2026-12345"

LOCAL_FILE = (
    "data/raw/historical/"
    "historical_deliveries.csv"
)

S3_KEY = (
    "bronze/historical/"
    "historical_deliveries.csv"
)

session = boto3.Session(
    profile_name="default",
    region_name="ap-south-1"
)

s3 = session.client("s3")

try:
    s3.upload_file(
        LOCAL_FILE,
        BUCKET_NAME,
        S3_KEY
    )

    print("Upload successful!")
    print(f"s3://{BUCKET_NAME}/{S3_KEY}")

except FileNotFoundError:
    print("Local CSV file was not found.")

except ClientError as error:
    print("AWS upload failed:")
    print(error)
