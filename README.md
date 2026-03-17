\# 🚀 Cloud Threat Detection \& Security Audit (AWS)



This project simulates a real-world cloud security monitoring system for a healthcare company.



\## 🧠 Project Overview

A mid-sized healthcare company ("Medicover") is expanding rapidly in the cloud. The security team monitors risks such as:

\- Public S3 buckets exposing sensitive data

\- Overly permissive IAM users

\- Open security groups (0.0.0.0/0)

\- Suspicious login attempts



\## 🏗️ Architecture

\- CloudFormation → Deploys intentionally insecure resources

\- GuardDuty → Detects threats

\- AWS Config → Identifies misconfigurations

\- Lambda → Performs custom security audits

\- SNS → Sends real-time alerts



\## ⚙️ Services Used

\- AWS CloudFormation

\- Amazon GuardDuty

\- AWS Config

\- AWS Lambda

\- Amazon SNS

\- Amazon EC2

\- Amazon S3

\- AWS IAM



\## 🚨 Security Scenarios Simulated

\- Public S3 bucket exposure

\- IAM user with AdministratorAccess

\- Open SSH access (0.0.0.0/0)

\- Suspicious API activity



\## 💻 Sample Lambda Code

```python

import boto3



iam = boto3.client('iam')

s3 = boto3.client('s3')



def lambda\_handler(event, context):

&#x20;   findings = \[]

&#x20;   users = iam.list\_users()\['Users']

&#x20;   for user in users:

&#x20;       policies = iam.list\_attached\_user\_policies(UserName=user\['UserName'])

&#x20;       for policy in policies\['AttachedPolicies']:

&#x20;           if policy\['PolicyName'] == 'AdministratorAccess':

&#x20;               findings.append(f"IAM user {user\['UserName']} has admin access")

&#x20;   buckets = s3.list\_buckets()\['Buckets']

&#x20;   for bucket in buckets:

&#x20;       findings.append(f"Checked bucket: {bucket\['Name']}")

&#x20;   return findings

```



\## 📚 Lessons Learned

\- Importance of least privilege IAM

\- Continuous monitoring is critical

\- Automated detection reduces human error



\## 🧹 Cleanup

\- Delete CloudFormation stack

\- Disable GuardDuty

\- Remove Config rules

\- Delete Lambda function

\- Delete SNS topic



\## 👨‍💻 Author

sammyboy80

