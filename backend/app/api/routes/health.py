from fastapi import APIRouter
from app.db.connection import check_db

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "ok", "db": check_db()}