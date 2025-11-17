import os
from fastapi import FastAPI
from app.api.routes import router as api_router
from app.api.admin_routes import router as admin_router

app = FastAPI(title='AI Dynamic Loan Offer API - V2')

app.include_router(api_router, prefix='/api/v1')
app.include_router(admin_router, prefix='/api/v1/admin')

@app.get('/health')
def health():
    return {'status': 'ok', 'version': 'v2'}
