import json
from fastapi import APIRouter
from app.core.config import settings
from app.services.model_loader import registry

router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "online",
        "models_loaded": registry.is_loaded,
        "classes": list(registry.class_indices.values()) if registry.is_loaded else [],
    }


@router.get("/model-metrics")
def get_model_metrics():
    metrics_file = settings.MODELS_DIR / "evaluation_metrics.json"
    if not metrics_file.exists():
        return {"available": False}
    with open(metrics_file, "r", encoding="utf-8") as f:
        return {"available": True, "metrics": json.load(f)}
