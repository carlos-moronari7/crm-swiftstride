from minio import Minio
from minio.error import S3Error
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)

class MinioClient:
    def __init__(self):
        self.client = Minio(
            settings.MINIO_ENDPOINT,
            access_key=settings.MINIO_ROOT_USER,
            secret_key=settings.MINIO_ROOT_PASSWORD,
            secure=False  # Set to True if using HTTPS
        )
        self.bucket_name = settings.MINIO_BUCKET_NAME
        self._ensure_bucket_exists()

    def _ensure_bucket_exists(self):
        try:
            found = self.client.bucket_exists(self.bucket_name)
            if not found:
                self.client.make_bucket(self.bucket_name)
                logger.info(f"Bucket '{self.bucket_name}' created.")
            else:
                logger.info(f"Bucket '{self.bucket_name}' already exists.")
        except S3Error as e:
            logger.error(f"Error checking or creating bucket: {e}")
            raise

    def upload_file(self, file_data, file_name: str, content_type: str):
        try:
            result = self.client.put_object(
                self.bucket_name,
                file_name,
                file_data,
                length=-1, # Unknown length for stream
                part_size=10*1024*1024, # 10MB part size
                content_type=content_type
            )
            logger.info(f"'{file_name}' is successfully uploaded as object '{result.object_name}' to bucket '{result.bucket_name}'.")
            return result.object_name
        except S3Error as e:
            logger.error(f"Error uploading file: {e}")
            raise

# Create a single instance to be used throughout the app
storage_client = MinioClient()