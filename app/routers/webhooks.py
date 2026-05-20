from fastapi import APIRouter

router = APIRouter(prefix="/webhooks", tags=["webhooks"])

@router.post("/example")
async def receive_event(payload: dict):
    return {"status": "event received"}

