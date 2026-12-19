from fastapi import FastAPI
from app.config import settings
from app.routers import users, tasks

app = FastAPI(title=settings.APP_NAME)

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