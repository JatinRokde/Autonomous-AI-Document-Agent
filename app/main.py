from fastapi import FastAPI

from app.api.routes import router

from app.database.database import Base, engine

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Fluid AI Autonomous Agent",
    version="1.0.0"
)

app.include_router(router)