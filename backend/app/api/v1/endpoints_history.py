from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db.models_orm import ScanHistory
from app.schemas.history_schema import ScanHistoryItem

router = APIRouter()


@router.get("/history", response_model=List[ScanHistoryItem])
def list_history(limit: int = 10, db: Session = Depends(get_db)):
    return db.query(ScanHistory).order_by(ScanHistory.id.desc()).limit(limit).all()


@router.delete("/history")
def clear_history(db: Session = Depends(get_db)):
    deleted = db.query(ScanHistory).delete()
    db.commit()
    return {"deleted": deleted}
