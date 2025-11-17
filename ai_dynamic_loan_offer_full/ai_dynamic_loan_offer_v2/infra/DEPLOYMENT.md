# Deployment steps (GCP)
1. Set project
   gcloud config set project YOUR_PROJECT_ID
2. Enable APIs
   gcloud services enable compute.googleapis.com run.googleapis.com storage.googleapis.com documentai.googleapis.com aiplatform.googleapis.com secretmanager.googleapis.com cloudbuild.googleapis.com
3. Create GCS bucket for uploads:
   gsutil mb -l us-central1 gs://YOUR_BUCKET_NAME
4. Provision AlloyDB / Postgres with pgvector extension (if using RAG)
5. Deploy with Cloud Build:
   gcloud builds submit --config infra/cloudbuild.yaml .
