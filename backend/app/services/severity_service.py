from app.core.config import settings
from app.schemas.prediction_schema import SeverityAnalysis


def calculate_severity(infected_area_percent: float) -> SeverityAnalysis:
    if infected_area_percent < settings.SEVERITY_LOW_MAX:
        return SeverityAnalysis(
            infected_area_percent=infected_area_percent,
            severity_level="Ringan",
            severity_badge_color="#10b981",
        )
    if infected_area_percent <= settings.SEVERITY_MEDIUM_MAX:
        return SeverityAnalysis(
            infected_area_percent=infected_area_percent,
            severity_level="Sedang",
            severity_badge_color="#f59e0b",
        )
    return SeverityAnalysis(
        infected_area_percent=infected_area_percent,
        severity_level="Kritis",
        severity_badge_color="#ef4444",
    )
