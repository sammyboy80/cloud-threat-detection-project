import boto3
import json
from botocore.exceptions import ClientError
from botocore.config import Config

config = Config(
    connect_timeout=5,
    read_timeout=10,
    retries={'max_attempts': 2}
)

iam = boto3.client('iam', config=config)
s3 = boto3.client('s3', config=config)

def lambda_handler(event, context):
    findings = []

    # === IAM Check ===
    try:
        users = iam.list_users()['Users']
        for user in users:
            user_name = user['UserName']
            try:
                attached_policies = iam.list_attached_user_policies(
                    UserName=user_name
                )['AttachedPolicies']
                for policy in attached_policies:
                    if policy['PolicyName'] == 'AdministratorAccess':
                        findings.append(
                            f"IAM user '{user_name}' has AdministratorAccess."
                        )
            except ClientError as e:
                findings.append(f"Could not check policies for {user_name}: {str(e)}")

    except ClientError as e:
        findings.append(f"Could not list IAM users: {str(e)}")

    # === S3 Check ===
    try:
        buckets = s3.list_buckets()['Buckets']
        for bucket in buckets:
            bucket_name = bucket['Name']

            # ACL Check
            try:
                acl = s3.get_bucket_acl(Bucket=bucket_name)
                for grant in acl['Grants']:
                    grantee = grant.get('Grantee', {})
                    if grantee.get('URI') == "http://acs.amazonaws.com/groups/global/AllUsers":
                        findings.append(f"S3 bucket '{bucket_name}' is PUBLIC via ACL.")
            except ClientError as e:
                findings.append(f"Could not check ACL for {bucket_name}: {str(e)}")

            # Bucket Policy Check
            try:
                policy_status = s3.get_bucket_policy_status(Bucket=bucket_name)
                if policy_status['PolicyStatus']['IsPublic']:
                    findings.append(f"S3 bucket '{bucket_name}' is PUBLIC via bucket policy.")
            except ClientError as e:
                error_code = e.response['Error']['Code']
                if error_code != 'NoSuchBucketPolicy':
                    findings.append(f"Could not check policy for {bucket_name}: {str(e)}")

    except ClientError as e:
        findings.append(f"Could not list S3 buckets: {str(e)}")

    return {
        'statusCode': 200,
        'findings': findings if findings else ["No insecure resources found."]
    }
