from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Integer, String
from app.db.database import Base


class ScanHistory(Base):
    __tablename__ = "scan_history"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    primary_diagnosis = Column(String, nullable=False)
    resnet_confidence = Column(Float, nullable=False)
    effnet_confidence = Column(Float, nullable=False)
    severity_level = Column(String, nullable=False)
    infected_area_percent = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
