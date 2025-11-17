from google.cloud import storage
from urllib.parse import urlparse

def download_gcs_to_bytes(gcs_uri: str) -> bytes:
    parsed = urlparse(gcs_uri)
    bucket_name = parsed.netloc
    blob_name = parsed.path.lstrip('/')
    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(blob_name)
    return blob.download_as_bytes()
