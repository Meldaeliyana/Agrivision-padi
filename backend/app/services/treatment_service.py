import json
import re
from app.core.config import settings
from app.schemas.prediction_schema import TreatmentGuide

with open(settings.DATA_DIR / "treatment_db.json", "r", encoding="utf-8") as f:
    TREATMENT_DATA = json.load(f)


def normalize_disease_key(raw_label: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", raw_label).lower()
    if "bacterial" in cleaned or "blight" in cleaned:
        return "bacterialblight"
    if "brown" in cleaned or "spot" in cleaned:
        return "brownspot"
    if "blast" in cleaned:
        return "blast"
    if "tungro" in cleaned:
        return "tungro"
    return cleaned


def format_display_name(raw_label: str) -> str:
    mapping = {
        "bacterialblight": "Bacterial Blight",
        "blast": "Blast",
        "brownspot": "Brown Spot",
        "tungro": "Tungro",
    }
    return mapping.get(normalize_disease_key(raw_label), raw_label)


def get_treatment_guide(predicted_label: str) -> TreatmentGuide:
    key = normalize_disease_key(predicted_label)
    entry = TREATMENT_DATA.get(key) or next(iter(TREATMENT_DATA.values()))
    return TreatmentGuide(**entry)
