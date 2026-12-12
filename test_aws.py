
import boto3

session = boto3.Session(
    profile_name="default",
    region_name="ap-south-1"
)

sts = session.client("sts")

identity = sts.get_caller_identity()

print("FoodFlow AWS Connection Successful!")
print("Account ID:", identity["Account"])
print("User ARN:", identity["Arn"])
