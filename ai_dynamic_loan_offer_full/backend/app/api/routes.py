import uuid, os, json
from fastapi import APIRouter, UploadFile, File, BackgroundTasks, HTTPException
from app.services.ingestion import handle_upload
from app.services.scoring import schedule_score_for_app, get_offer_for_application
from app.db.simple_store import SimpleStore

router = APIRouter()
store = SimpleStore()

@router.post('/apply')
async def apply(file: UploadFile = File(...), background_tasks: BackgroundTasks = None):
    app_id = str(uuid.uuid4())
    filename = await handle_upload(app_id, file)
    store.save_app(app_id, {'file': filename, 'status':'uploaded'})
    if background_tasks:
        background_tasks.add_task(schedule_score_for_app, app_id)
    return {'app_id': app_id, 'status':'processing'}

@router.get('/offer/{app_id}')
def get_offer(app_id: str):
    data = store.get_app(app_id)
    if not data:
        raise HTTPException(status_code=404, detail='app_id not found')
    if data.get('offer'):
        return data['offer']
    offer = get_offer_for_application(app_id)
    if offer:
        return offer
    return {'status': 'processing'}
