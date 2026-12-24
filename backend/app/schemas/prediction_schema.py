from typing import Dict, List
from pydantic import BaseModel


class ModelPredictionDetail(BaseModel):
    model_name: str
    predicted_class: str
    confidence: float
    inference_time_ms: float
    all_probabilities: Dict[str, float]


class SeverityAnalysis(BaseModel):
    infected_area_percent: float
    severity_level: str
    severity_badge_color: str


class TreatmentGuide(BaseModel):
    disease_name_id: str
    scientific_pathogen: str
    symptoms_summary: str
    impact_if_untreated: str
    organic_cultural_actions: List[str]
    chemical_active_ingredients: List[str]
    prevention_tips: List[str]


class PredictionResponse(BaseModel):
    status: str = "success"
    record_id: int
    filename: str
    primary_diagnosis: str
    agreement_status: str
    resnet50: ModelPredictionDetail
    efficientnetb0: ModelPredictionDetail
    severity: SeverityAnalysis
    gradcam_overlay_base64: str
    original_image_base64: str
    treatment: TreatmentGuide
