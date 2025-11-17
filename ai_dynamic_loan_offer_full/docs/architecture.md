# Architecture (Demo)

This is a simplified local-demo architecture. When deployed on GCP, replace local storage with GCS,
use Document AI for document parsing, and Vertex AI for model serving.

Components:
- Frontend (React) -> Cloud Run (or local dev server)
- Backend (FastAPI) -> Cloud Run
- Storage: local `storage/` folder or GCS bucket
- ML: local XGBoost model or Vertex AI endpoint
- LLM: Gemini (via API) or local heuristic fallback
