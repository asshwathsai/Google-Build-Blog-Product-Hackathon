import os, uuid
from google.cloud.aiplatform.gapic import PredictionServiceClient
from google.protobuf import json_format
from google.protobuf.struct_pb2 import Value
import psycopg2
from psycopg2.extras import execute_values

PROJECT = os.environ.get('PROJECT_ID')
REGION = os.environ.get('REGION', 'us-central1')
EMBED_ENDPOINT_ID = os.environ.get('VERTEX_EMBED_ENDPOINT_ID')
ALLLOYDB_CONN = os.environ.get('ALLLOYDB_CONN')

def embed_texts(texts: list):
    client_options = {'api_endpoint': f'{REGION}-aiplatform.googleapis.com'}
    client = PredictionServiceClient(client_options=client_options)
    instances = [json_format.ParseDict({'content': t}, Value()) for t in texts]
    endpoint = f'projects/{PROJECT}/locations/{REGION}/endpoints/{EMBED_ENDPOINT_ID}'
    from google.cloud.aiplatform.gapic.types import PredictRequest
    request = PredictRequest(endpoint=endpoint, instances=instances)
    response = client.predict(request=request)
    vectors = [json_format.MessageToDict(p).get('embedding') or json_format.MessageToDict(p).get('vector') for p in response.predictions]
    return vectors

def upsert_documents_to_pg(documents):
    conn = psycopg2.connect(ALLLOYDB_CONN)
    cur = conn.cursor()
    sql = """INSERT INTO documents (id, user_id, doc_type, text_content, embedding)
             VALUES %s ON CONFLICT (id) DO UPDATE SET text_content = EXCLUDED.text_content, embedding = EXCLUDED.embedding"""
    values = [(d['id'], d.get('user_id'), d.get('doc_type'), d.get('text'), d.get('embedding')) for d in documents]
    execute_values(cur, sql, values)
    conn.commit()
    cur.close()
    conn.close()
