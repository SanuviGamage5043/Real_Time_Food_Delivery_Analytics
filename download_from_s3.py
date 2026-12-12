import boto3

session = boto3.Session(
    profile_name="default",
    region_name="ap-south-1"
)

s3 = session.client("s3")

s3.download_file(
    "foodflow-data-2026-12345",
    "bronze/sample_orders.csv",
    "downloaded_orders.csv"
)

print("File downloaded successfully!")