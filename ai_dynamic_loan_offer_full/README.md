# AI-Powered Dynamic Loan Offer Generator - Full Implementation (Demo)

This repository contains a runnable demo of the **AI-Powered Dynamic Loan Offer Generator**.
It is designed to run locally (with optional Google Cloud integration). The stack includes:

- FastAPI backend (Cloud Run-ready)
- React frontend (Vite)
- ML model (XGBoost) with training script
- Document intelligence stubs (Document AI fallback)
- Gemini reasoning stubs (LLM fallback)
- Local file storage fallback if GCS is not configured

## Quickstart (local demo)

### Prereqs
- Python 3.10+
- Node 18+ / npm
- Docker (optional, for container build)

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# train the sample model (creates ml/model/xgb.model)
cd ../ml && python train.py
cd ../backend

# run backend
uvicorn app.main:app --reload --port 8080
# health: http://localhost:8080/health
```

### Frontend
```bash
cd frontend
npm install
npm run dev
# open http://localhost:5173
```

### Demo flow
1. Open frontend
2. Upload a CSV with two columns: `date,amount` (date in YYYY-MM-DD)
3. The app will POST to backend `/api/v1/apply`, backend will compute features, score and return an app_id.
4. Visit `/offer/{app_id}` in frontend to see the generated offer and explanation.

### Google Cloud integration (optional)
- Configure `GOOGLE_APPLICATION_CREDENTIALS` env var and enable the Document AI and Vertex AI APIs.
- Backend will automatically attempt to use GCS, Document AI, and Vertex endpoints if configured.
- See `infra/DEPLOYMENT.md` for GCP steps.

