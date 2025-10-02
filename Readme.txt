# AWS Lambda + S3 + DynamoDB + SES Project

This project demonstrates how to build a **serverless workflow** using AWS services:
- **S3** → Upload a file
- **Lambda** → Triggered by the upload
- **DynamoDB** → Stores file metadata
- **SES** → Sends email notification about the upload

---

## 🚀 Workflow
1. Upload a file to the **source S3 bucket**.
2. Lambda:
   - Copies the file to the **target S3 bucket**.
   - Saves metadata (file name, size, source & destination) to **DynamoDB**.
   - Sends an **SES email notification** to verified recipients.

---

## 🛠 Requirements
- Two S3 buckets (source & target).
- One DynamoDB table (e.g., `FileMetadata` with `FileName` as primary key).
- Amazon SES with **verified sender & recipient emails**.
- Lambda execution role with permissions:
  - `AmazonS3FullAccess`
  - `AmazonDynamoDBFullAccess`
  - `AmazonSESFullAccess`

---

## 📂 Files
- `lambda_function.py` → The Lambda function code
- `role-policy.json` → IAM policy for the Lambda role
- `README.md` → Project documentation

---

## 📌 How to Deploy
1. Create an S3 bucket for source & target.
2. Create a DynamoDB table.
3. Verify emails in SES.
4. Create a Lambda function with runtime **Python 3.13**.
5. Attach the IAM role with policy (`role-policy.json`).
6. Add S3 trigger (ObjectCreated:Put).
7. Upload a file to source bucket → Watch the magic happen 🎉
