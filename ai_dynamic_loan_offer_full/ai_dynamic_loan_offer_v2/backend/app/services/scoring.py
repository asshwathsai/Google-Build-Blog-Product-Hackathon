import os
from app.db.simple_store import SimpleStore
from app.services.features import extract_features_from_bytes
from app.services.model import call_local_model_predict
from app.services.vertex_predict import predict_vertex
from app.services.gemini_client import explain_with_gemini
from app.utils.gcs_helper import download_gcs_to_bytes
from app.services.docai_processor import process_document_gcs, extract_text_and_tables

store = SimpleStore()

def schedule_score_for_app(app_id):
    data = store.get_app(app_id)
    if not data:
        return
    file_path = data.get('file')
    content = b''
    if file_path and file_path.startswith('gs://'):
        try:
            content = download_gcs_to_bytes(file_path)
            try:
                doc = process_document_gcs(file_path)
                parsed = extract_text_and_tables(doc)
                data['doc_parsed'] = parsed
            except Exception as e:
                data['docai_error'] = str(e)
        except Exception as e:
            content = b''
    else:
        try:
            with open(file_path, 'rb') as f:
                content = f.read()
        except Exception:
            content = b''

    features = extract_features_from_bytes(content)
    pred = None
    try:
        if os.environ.get('VERTEX_ENDPOINT_ID'):
            pred = predict_vertex(features)
    except Exception as e:
        data['vertex_error'] = str(e)
    if not pred:
        pred = call_local_model_predict(features)
    offer = map_prediction_to_offer(pred, features)
    explanation = explain_with_gemini(features, pred, offer)
    result = {'features': features, 'prediction': pred, 'offer': offer, 'explanation': explanation}
    store.save_app(app_id, {'file': file_path, 'status':'scored', 'offer': result})
    return result

def get_offer_for_application(app_id):
    data = store.get_app(app_id)
    if not data:
        return None
    return data.get('offer')

def map_prediction_to_offer(prediction, features):
    risk = int(prediction.get('risk',50)) if isinstance(prediction, dict) else int(prediction)
    income = features.get('median_monthly_income', 0)
    if risk < 30:
        amount = int(max(20000, income * 2))
        rate = 10.0
        term = 12
    elif risk < 60:
        amount = int(max(10000, income * 1))
        rate = 14.0
        term = 9
    else:
        amount = int(max(2000, income * 0.3))
        rate = 20.0
        term = 6
    return {'risk': risk, 'amount': amount, 'term_months': term, 'interest_rate': rate}
