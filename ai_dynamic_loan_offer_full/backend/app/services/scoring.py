import os, time, json
from app.db.simple_store import SimpleStore
from app.services.features import extract_features_from_bytes
from app.services.model import call_local_model_predict
from app.services.gemini_reasoner import generate_explanation

store = SimpleStore()

def schedule_score_for_app(app_id):
    data = store.get_app(app_id)
    if not data:
        return
    file_path = data.get('file')
    if file_path.startswith('gs://'):
        content = b''
    else:
        with open(file_path, 'rb') as f:
            content = f.read()
    features = extract_features_from_bytes(content)
    prediction = call_local_model_predict(features)
    offer = map_prediction_to_offer(prediction, features)
    explanation = generate_explanation(features, prediction, offer)
    result = {'features': features, 'prediction': prediction, 'offer': offer, 'explanation': explanation}
    store.save_app(app_id, {'file': file_path, 'status':'scored', 'offer': result})
    return result

def get_offer_for_application(app_id):
    data = store.get_app(app_id)
    if not data:
        return None
    return data.get('offer')

def map_prediction_to_offer(prediction, features):
    risk = prediction.get('risk', 50)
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
