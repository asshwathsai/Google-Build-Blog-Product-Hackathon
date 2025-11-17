import os, pickle, json, numpy as np
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', '..', 'ml', 'model', 'xgb.model')

def call_local_model_predict(features: dict):
    try:
        from xgboost import Booster, DMatrix
        if os.path.exists(MODEL_PATH):
            bst = Booster()
            bst.load_model(MODEL_PATH)
            arr = [features.get('median_monthly_income',0), features.get('monthly_expense_std',0), features.get('txn_count',0)]
            d = DMatrix([arr])
            prob = float(bst.predict(d)[0])
            risk = int(min(100, max(0, prob*100)))
            return {'risk': risk, 'prob_default': prob}
    except Exception:
        income = features.get('median_monthly_income',0)
        risk = int(max(5, min(95, 80 - income/100)))
        return {'risk': risk, 'prob_default': None}
    return {'risk': 50, 'prob_default': None}
