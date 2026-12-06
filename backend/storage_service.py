import os
from io import BytesIO

from azure.identity import DefaultAzureCredential
from azure.storage.blob import (
    BlobServiceClient,
    ContentSettings,
)
from dotenv import load_dotenv

load_dotenv()

ACCOUNT_URL = os.getenv("AZURE_STORAGE_ACCOUNT_URL")

CONNECTION_STRING = os.getenv(
    "AZURE_STORAGE_CONNECTION_STRING"
)

CONTAINER_NAME = os.getenv(
    "AZURE_STORAGE_CONTAINER", "energy-reports"
)


def get_container_client():

    # Production: Microsoft Entra / Managed Identity
    if ACCOUNT_URL:
        credential = DefaultAzureCredential()

        service = BlobServiceClient(
            account_url=ACCOUNT_URL,
            credential=credential
        )

    # Local development / legacy deployment
    elif CONNECTION_STRING:
        service = BlobServiceClient.from_connection_string(
            CONNECTION_STRING
        )

    else:
        raise RuntimeError(
            "Azure Storage authentication is not configured"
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