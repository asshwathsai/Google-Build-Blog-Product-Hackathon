import os
from google.cloud import storage
from app.utils.csv_parser import parse_csv_bytes

LOCAL_STORAGE = os.environ.get('LOCAL_STORAGE', './storage')
GCS_BUCKET = os.environ.get('GCS_BUCKET', '')

async def handle_upload(app_id, file):
    content = await file.read()
    os.makedirs(LOCAL_STORAGE, exist_ok=True)
    local_path = f"{LOCAL_STORAGE}/{app_id}_{file.filename}"
    with open(local_path, 'wb') as f:
        f.write(content)
    if GCS_BUCKET:
        client = storage.Client()
        bucket = client.bucket(GCS_BUCKET)
        blob = bucket.blob(f'uploads/{app_id}/{file.filename}')
        blob.upload_from_string(content, content_type=file.content_type)
        return f'gs://{GCS_BUCKET}/uploads/{app_id}/{file.filename}'
    return local_path
