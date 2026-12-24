from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
BACKEND_DIR = ROOT_DIR / "backend"


class Settings(BaseSettings):
    APP_NAME: str = "AgriVision Padi"
    APP_ENV: str = "development"
    HOST: str = "127.0.0.1"
    PORT: int = 8000

    KAGGLE_API_TOKEN: str = ""
    KAGGLEHUB_CACHE: str = str(ROOT_DIR / "dataset_cache")

    IMAGE_SIZE: int = 224
    MAX_UPLOAD_MB: int = 10
    SEVERITY_LOW_MAX: float = 15.0
    SEVERITY_MEDIUM_MAX: float = 35.0

    MODELS_DIR: Path = BACKEND_DIR / "models"
    STORAGE_DIR: Path = BACKEND_DIR / "storage"
    UPLOADS_DIR: Path = BACKEND_DIR / "storage" / "uploads"
    GRADCAM_DIR: Path = BACKEND_DIR / "storage" / "gradcam_outputs"
    DB_PATH: Path = BACKEND_DIR / "storage" / "agrivision_history.db"
    DATA_DIR: Path = BACKEND_DIR / "app" / "data"
    FRONTEND_DIR: Path = ROOT_DIR / "frontend"

    model_config = SettingsConfigDict(env_file=str(ROOT_DIR / ".env"), extra="ignore")


settings = Settings()
