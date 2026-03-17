# 🚀 Cloud Threat Detection & Security Audit (AWS)

This project simulates a real-world cloud security monitoring system for a healthcare company. It demonstrates how to detect threats, enforce compliance, and automate security audits using AWS services.

---

## 🧠 Project Overview

A mid-sized healthcare company ("Medicover") is expanding rapidly in the cloud. The security team struggles to monitor risks such as:

- Public S3 buckets exposing sensitive data
- Overly permissive IAM users
- Open security groups (0.0.0.0/0)
- Suspicious login attempts

This project builds an automated system to detect and respond to these risks in near real-time.

---

## 🏗️ Architecture

The system combines multiple AWS security services:

- **CloudFormation** → Deploys intentionally insecure resources (for testing)
- **GuardDuty** → Detects threats (e.g., brute force, malicious activity)
- **AWS Config** → Identifies misconfigurations
- **Lambda** → Performs custom security audits
- **SNS** → Sends real-time alerts

---

## 🔍 Key Features

✅ Detects suspicious activity using GuardDuty
✅ Identifies misconfigurations using AWS Config
✅ Performs custom audits on IAM & S3 using Lambda
✅ Sends real-time alerts via SNS
✅ Uses Infrastructure as Code (CloudFormation)

---

## ⚙️ Services Used

- AWS CloudFormation
- Amazon GuardDuty
- AWS Config
- AWS Lambda
- Amazon SNS
- Amazon EC2
- Amazon S3
- AWS IAM

---

## 🚨 Security Scenarios Simulated

- Public S3 bucket exposure
- IAM user with AdministratorAccess
- Open SSH access (0.0.0.0/0)
- Suspicious API activity

---

## 🧪 How It Works

1. Deploy insecure resources using CloudFormation
2. Enable GuardDuty for threat detection
3. Enable AWS Config rules for compliance checks
4. Run Lambda function to audit IAM & S3
5. Send alerts via SNS

---

## 📸 Screenshots

### 1️⃣ CloudFormation — Stack Deployed
![CloudFormation Stack Events](screenshots/CloudFormation/01-cloudformation-stack-events.png)
![CloudFormation Complete](screenshots/CloudFormation/02-cloudformation-complete.png)
![CloudFormation Resources](screenshots/CloudFormation/03-cloudformation-resources.png)

---

### 2️⃣ IAM & S3 — Insecure Resources Created
![IAM Admin Access](screenshots/IAM%20%20Insecure%20User/04-iam-admin-access.png)
![S3 Public Bucket](screenshots/IAM%20%20Insecure%20User/05-s3-public-bucket.png)

---

### 3️⃣ GuardDuty — Threat Detection
![GuardDuty Enabled](screenshots/GuardDuty%20%20Threat%20Detection/06-guardduty-enabled.png)
![GuardDuty Findings List](screenshots/GuardDuty%20%20Threat%20Detection/07-guardduty-findings-list.png)
![GuardDuty Finding Detail](screenshots/GuardDuty%20%20Threat%20Detection/08-guardduty-finding-detail.png)

---

### 4️⃣ AWS Config — Compliance Check
![Config Rules List](screenshots/AWS%20Config%20Compliance%20Check/09-config-rules-list.png)
![Config NON_COMPLIANT](screenshots/AWS%20Config%20Compliance%20Check/10-config-noncompliant.png)
![Config Resource Timeline](screenshots/AWS%20Config%20Compliance%20Check/11-config-resource-timeline.png)

---

### 5️⃣ Lambda — Security Audit Running
![Lambda Function Overview](screenshots/Lambda%20Security%20Audit/12-lambda-function-overview.png)
![Lambda Test Result](screenshots/Lambda%20Security%20Audit/13-lambda-test-result.png)
![CloudWatch Logs](screenshots/Lambda%20Security%20Audit/14-cloudwatch-logs.png)

---

### 6️⃣ SNS — Alert Sent
![SNS Topic](screenshots/SNS%20Alert%20Sent/15-sns-topic.png)
![SNS Subscription](screenshots/SNS%20Alert%20Sent/16-sns-subscription.png)
![SNS Email Alert](screenshots/SNS%20Alert%20Sent/17-sns-email-alert.png)

---

## 💻 Sample Lambda Code

```python
import boto3

iam = boto3.client('iam')
s3 = boto3.client('s3')

def lambda_handler(event, context):
    findings = []

    users = iam.list_users()['Users']
    for user in users:
        policies = iam.list_attached_user_policies(UserName=user['UserName'])
        for policy in policies['AttachedPolicies']:
            if policy['PolicyName'] == 'AdministratorAccess':
                findings.append(f"IAM user {user['UserName']} has admin access")

    buckets = s3.list_buckets()['Buckets']
    for bucket in buckets:
        findings.append(f"Checked bucket: {bucket['Name']}")

    return findings
```

---

## 📚 Lessons Learned

- Importance of least privilege IAM
- Continuous monitoring is critical in cloud environments
- Automated detection reduces human error
- Combining multiple tools improves security visibility

---

## 🧹 Cleanup

1. Delete CloudFormation stack
2. Disable GuardDuty
3. Remove Config rules
4. Delete Lambda function
5. Delete SNS topic

---

## 🎯 Why This Project Matters

This project demonstrates real-world cloud security engineering skills:

- Threat detection
- Compliance monitoring
- Security automation
- Incident alerting

---

## 👨‍💻 Author

**sammyboy80**
[GitHub Profile](https://github.com/sammyboy80)
