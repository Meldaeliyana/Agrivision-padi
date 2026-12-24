from datetime import datetime
from pydantic import BaseModel


class ScanHistoryItem(BaseModel):
    id: int
    filename: str
    primary_diagnosis: str
    resnet_confidence: float
    effnet_confidence: float
    severity_level: str
    infected_area_percent: float
    created_at: datetime

    class Config:
        from_attributes = True
