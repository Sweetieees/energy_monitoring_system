import os
from io import BytesIO

from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv
from azure.storage.blob import ContentSettings

load_dotenv()

CONNECTION_STRING = os.getenv(
    "AZURE_STORAGE_CONNECTION_STRING"
)
CONTAINER_NAME = os.getenv(
    "AZURE_STORAGE_CONTAINER", "energy-reports"
)


def get_container_client():
    if not CONNECTION_STRING:
        raise RuntimeError(
            "Azure Storage connection string is missing"
        )

    service = BlobServiceClient.from_connection_string(
        CONNECTION_STRING
    )

    return service.get_container_client(CONTAINER_NAME)


def upload_csv(content: bytes, filename: str):
    container = get_container_client()
    blob = container.get_blob_client(filename)

    blob.upload_blob(
        content,
        overwrite=False,
        content_settings=ContentSettings(
            content_type="text/csv; charset=utf-8"
        )
    )

    return filename


def download_csv(filename: str) -> BytesIO:
    container = get_container_client()
    blob = container.get_blob_client(filename)

    data = blob.download_blob().readall()

    return BytesIO(data)
