"""
main.py
-------
Starts FastAPI and includes all routes.

Run with:
    uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

Swagger docs available at:
    http://localhost:8000/docs
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app import models  # noqa: F401  (import so tables are registered on Base)

from app.auth import router as auth_router
from app.environment import router as environment_router
from app.social import router as social_router
from app.governance import router as governance_router
from app.challenge import router as challenge_router
from app.dashboard import router as dashboard_router

# Creates all tables in MySQL if they don't already exist.
# Your teammate just needs the empty database created beforehand.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ESG Gamification Platform API",
    description="Hackathon backend: Environment, Social, Governance + gamified challenges",
    version="1.0.0",
)

# Allow the React frontend (any origin during the hackathon) to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------
# ROUTES
# ---------------------------------------------------------------------

app.include_router(auth_router)
app.include_router(environment_router)
app.include_router(social_router)
app.include_router(governance_router)
app.include_router(challenge_router)
app.include_router(dashboard_router)


@app.get("/")
def root():
    return {"message": "ESG Gamification Platform API is running", "docs": "/docs"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
