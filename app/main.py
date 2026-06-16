from fastapi import FastAPI

from app.core.database import Base, engine
from app.routers import auth, tasks

# Creates tables on startup if they don't exist (fine for dev; we'll use proper migrations later for production)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Manager API", version="0.1.0")

app.include_router(auth.router)
app.include_router(tasks.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}