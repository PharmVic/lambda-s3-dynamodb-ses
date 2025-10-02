import boto3

# Clients
s3_client = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
ses_client = boto3.client('ses')

# ✅ Change these
DESTINATION_BUCKET = "your-target-bucket"
TABLE_NAME = "FileMetadata"
SENDER_EMAIL = "your-sender@example.com"
RECIPIENT_EMAIL = "your-recipient@example.com"


def lambda_handler(event, context):
    print("EVENT:", event)

    # Extract S3 event info
    record = event['Records'][0]
    source_bucket = record['s3']['bucket']['name']
    file_key = record['s3']['object']['key']
    file_size = record['s3']['object'].get('size', 0)

    try:
        # 1️⃣ Copy file to target bucket
        copy_source = {'Bucket': source_bucket, 'Key': file_key}
        s3_client.copy_object(
            CopySource=copy_source,
            Bucket=DESTINATION_BUCKET,
            Key=file_key
        )
        print(f"✅ Copied {file_key} to {DESTINATION_BUCKET}")

        # 2️⃣ Save metadata to DynamoDB
        table = dynamodb.Table(TABLE_NAME)
        table.put_item(
            Item={
                'FileName': file_key,
                'SourceBucket': source_bucket,
                'DestinationBucket': DESTINATION_BUCKET,
                'FileSize': file_size
            }
        )
        print(f"✅ Metadata saved to DynamoDB for {file_key}")

        # 3️⃣ Send SES email notification
        subject = f"📂 New File Uploaded: {file_key}"
        body = (
            f"A new file has been processed.\n\n"
            f"Source bucket: {source_bucket}\n"
            f"Destination bucket: {DESTINATION_BUCKET}\n"
            f"File name: {file_key}\n"
            f"Size: {file_size} bytes"
        )

        response = ses_client.send_email(
            Source=SENDER_EMAIL,
            Destination={"ToAddresses": [RECIPIENT_EMAIL]},
            Message={
                "Subject": {"Data": subject},
                "Body": {"Text": {"Data": body}}
            }
        )
        print("✅ Email sent! Message ID:", response['MessageId'])

        return {
            "statusCode": 200,
            "body": f"File {file_key} processed successfully!"
        }

    except Exception as e:
        print("❌ Error:", str(e))
        raise
