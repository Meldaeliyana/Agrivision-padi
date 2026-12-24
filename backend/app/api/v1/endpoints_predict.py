from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.exceptions import InvalidImageError, ModelNotReadyError
from app.db.database import get_db
from app.schemas.prediction_schema import PredictionResponse
from app.services.inference_engine import run_full_diagnosis

router = APIRouter()


@router.post("/predict", response_model=PredictionResponse)
async def predict_leaf(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File harus berupa gambar (JPG, PNG, WEBP).")

    contents = await file.read()
    if len(contents) > settings.MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(status_code=400, detail=f"Ukuran file maksimal {settings.MAX_UPLOAD_MB} MB.")

    try:
        return run_full_diagnosis(contents, file.filename or "leaf.jpg", db)
    except ModelNotReadyError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except InvalidImageError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Kesalahan internal: {str(e)}")
