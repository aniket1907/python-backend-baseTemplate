from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.v1 import base_routes

from app.db.base import Base
from app.db.session import engine

from app.models import User

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)

# Create DB tables
Base.metadata.create_all(bind=engine)

# CORS Configuration
origins = [
    "http://localhost:4200",   # Angular
    "http://localhost:3000",   # React
    "http://localhost:8081",   # Expo
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(
    base_routes.router,
    prefix="/api/v1"
)

@app.get("/")
def root():
    return {"message": "Backend is running 🚀"}