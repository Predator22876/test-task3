from fastapi import APIRouter


router = APIRouter(prefix="/campaigns", tags=["Компании"])

@router.post("")
async def create_campaign():
    return {"status": "ok"}