import os
from google.cloud import secretmanager

def access_secret(secret_name: str, project_id: str=None):
    project = project_id or os.environ.get('PROJECT_ID')
    client = secretmanager.SecretManagerServiceClient()
    name = f'projects/{project}/secrets/{secret_name}/versions/latest'
    response = client.access_secret_version(request={'name': name})
    return response.payload.data.decode('UTF-8')
