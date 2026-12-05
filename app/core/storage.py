import boto3
from botocore.config import Config
from app.config import settings
import uuid

# R2 client banao
def get_r2_client():
    return boto3.client(
        "s3",
        endpoint_url=settings.R2_ENDPOINT,
        aws_access_key_id=settings.R2_ACCESS_KEY,
        aws_secret_access_key=settings.R2_SECRET_KEY,
        config=Config(signature_version="s3v4"),
        region_name="auto"
    )

# File R2 pe upload karo
async def upload_to_r2(file_path: str, file_type: str) -> str:
    client = get_r2_client()
    
    # Unique filename
    extension = file_path.split(".")[-1]
    r2_key = f"{file_type}/{uuid.uuid4()}.{extension}"
    
    client.upload_file(
        file_path,
        settings.R2_BUCKET_NAME,
        r2_key
    )
    
    return r2_key  # R2 mein file ka path

# R2 se file download karo (processing ke liye)
def download_from_r2(r2_key: str, local_path: str):
    client = get_r2_client()
    client.download_file(
        settings.R2_BUCKET_NAME,
        r2_key,
        local_path
    )

# R2 se file delete karo
def delete_from_r2(r2_key: str):
    client = get_r2_client()
    client.delete_object(
        Bucket=settings.R2_BUCKET_NAME,
        Key=r2_key
    )