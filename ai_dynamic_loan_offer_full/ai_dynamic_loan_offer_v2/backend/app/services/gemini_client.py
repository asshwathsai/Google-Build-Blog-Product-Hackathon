import os
try:
    import google.generativeai as genai
except Exception:
    genai = None

GEN_MODEL = os.environ.get('GEN_MODEL','gemini-1.0')
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')

if genai and GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def generate_explanation_prompt(features: dict, prediction: dict, offer: dict) -> str:
    prompt = f"""
You are an underwriting assistant. Given features, model prediction and proposed offer, generate:
1) A short explanation (2-4 sentences) why the offer was given.
2) Top 3 contributing factors.
3) Two actionable recommendations to improve eligibility.

Features: {features}
Prediction: {prediction}
Offer: {offer}
"""
    return prompt

def explain_with_gemini(features: dict, prediction: dict, offer: dict) -> dict:
    prompt = generate_explanation_prompt(features, prediction, offer)
    if genai and GEMINI_API_KEY:
        try:
            res = genai.generate_text(model=GEN_MODEL, prompt=prompt, max_output_tokens=300)
            return {'explanation_text': res.text}
        except Exception as e:
            return {'explanation_text': f'Generation error: {e}'}
    # fallback heuristic explanation
    parts = []
    inc = features.get('median_monthly_income',0)
    parts.append('High income' if inc>30000 else 'Low or moderate income')
    parts.append(f"Risk: {prediction.get('risk')}")
    return {'explanation_text': ' ; '.join(parts)}
