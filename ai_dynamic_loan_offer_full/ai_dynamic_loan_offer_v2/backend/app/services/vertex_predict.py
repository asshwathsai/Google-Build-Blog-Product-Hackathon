import os
from google.cloud import aiplatform
from google.cloud.aiplatform.gapic import PredictionServiceClient
from google.cloud.aiplatform.gapic.types import PredictRequest
from google.protobuf import json_format
from google.protobuf.struct_pb2 import Value

PROJECT = os.environ.get('PROJECT_ID')
REGION = os.environ.get('REGION', 'us-central1')
ENDPOINT_ID = os.environ.get('VERTEX_ENDPOINT_ID')

def predict_vertex(features: dict):
    client_options = {'api_endpoint': f'{REGION}-aiplatform.googleapis.com'}
    client = PredictionServiceClient(client_options=client_options)
    endpoint = f'projects/{PROJECT}/locations/{REGION}/endpoints/{ENDPOINT_ID}'
    instance = json_format.ParseDict(features, Value())
    instances = [instance]
    request = PredictRequest(endpoint=endpoint, instances=instances)
    response = client.predict(request=request)
    preds = [json_format.MessageToDict(p) for p in response.predictions]
    return preds[0] if preds else None
