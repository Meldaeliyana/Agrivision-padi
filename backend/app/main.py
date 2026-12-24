from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.logging_config import setup_logging
from app.db.database import Base, engine
from app.services.model_loader import registry

setup_logging()
Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    registry.load_all()
    yield


app = FastAPI(title=settings.APP_NAME, version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

if (settings.FRONTEND_DIR / "assets").exists():
    app.mount("/assets", StaticFiles(directory=str(settings.FRONTEND_DIR / "assets")), name="assets")


@app.get("/")
def serve_index():
    return FileResponse(str(settings.FRONTEND_DIR / "index.html"))
