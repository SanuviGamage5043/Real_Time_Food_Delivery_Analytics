
import boto3
from botocore.exceptions import ClientError

# ==================================
# FOODFLOW AWS CONFIGURATION
# ==================================

BUCKET_NAME = "foodflow-data-2026-12345"
AWS_REGION = "ap-south-1"

LOCAL_FILE = r"data\raw\sample_orders.csv"
S3_FILE_KEY = "bronze/sample_orders.csv"

# ==================================
# CONNECT TO AWS
# ==================================

session = boto3.Session(
    profile_name="default",
    region_name=AWS_REGION
)

s3 = session.client("s3")

# ==================================
# VERIFY S3 CONNECTION
# ==================================

try:
    response = s3.list_buckets()

    print("Successfully connected to AWS!")

    print("\nAvailable buckets:")

    for bucket in response["Buckets"]:
        print(bucket["Name"])

except ClientError as error:
    print("AWS connection failed:")
    print(error)

# ==================================
# UPLOAD CSV TO S3
# ==================================

try:
    s3.upload_file(
        LOCAL_FILE,
        BUCKET_NAME,
        S3_FILE_KEY
    )

    print("\nFile uploaded successfully!")
    print(f"S3 location: s3://{BUCKET_NAME}/{S3_FILE_KEY}")

except ClientError as error:
    print("File upload failed:")
    print(error)

# ==================================
# LIST BRONZE FILES
# ==================================

try:
    response = s3.list_objects_v2(
        Bucket=BUCKET_NAME,
        Prefix="bronze/"
    )

    print("\nFiles inside Bronze:")

    for item in response.get("Contents", []):
        print(item["Key"])

except ClientError as error:
    print("Unable to list S3 files:")
    print(error)
