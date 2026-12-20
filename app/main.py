from fastapi import FastAPI
from app.config import settings
from app.routers import users, tasks
from app.core.logging_config import setup_logging

setup_logging()
import logging

logger = logging.getLogger(__name__)
app = FastAPI(title=settings.APP_NAME)
logger.info("PP2 backend application initialized")
app.include_router(
    users.router,
    prefix="/users",
    tags=["Users"]
)

app.include_router(
    tasks.router,
    prefix="/tasks",
    tags=["Tasks"]
)


@app.get("/")
def home():
    return {
        "message": "Backend is running!",
        "app_name": settings.APP_NAME,
        "debug": settings.DEBUG
    }