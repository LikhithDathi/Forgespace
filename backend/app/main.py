from fastapi import FastAPI

from app.core.config import settings
from app.core.logging import app_logger
from app.routers import workspace_router

from app.routers.document_router import router as document_router

from app.core.exception_handler import register_exception_handlers


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)


register_exception_handlers(app)


# Register routers
app.include_router(workspace_router)
app.include_router(document_router)


@app.get(
    "/",
    tags=["Health"],
    summary="Health Check",
)
def root():
    app_logger.info("Health endpoint accessed")

    return {
        "message": f"Welcome to {settings.app_name}",
        "version": settings.app_version,
        "status": "running",
    }