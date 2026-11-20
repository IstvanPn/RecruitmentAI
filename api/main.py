
import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from database.db import health_check


# ==================================================
# APPLICATION CONFIGURATION
# ==================================================

APP_NAME = "AI Recruitment Company API"
API_VERSION = "1.0.0"


# ==================================================
# FASTAPI APPLICATION
# ==================================================

app = FastAPI(
    title=APP_NAME,
    description=(
        "Backend API for the AI Recruitment Company. "
        "Provides the communication layer for recruitment "
        "agents, management interfaces and external websites."
    ),
    version=API_VERSION,
    docs_url="/docs",
    redoc_url="/redoc"
)


# ==================================================
# CORS CONFIGURATION
# ==================================================

allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "RECRUITMENT_ALLOWED_ORIGINS",
        "http://localhost:8501,http://127.0.0.1:8501,"
        "http://localhost:3000,http://localhost:5173"
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"]
)


# ==================================================
# ROOT ENDPOINT
# ==================================================

@app.get("/")
def root():

    return {
        "company": "AI Recruitment Company",
        "service": APP_NAME,
        "version": API_VERSION,
        "status": "operational",
        "documentation": "/docs"
    }


# ==================================================
# HEALTH ENDPOINT
# ==================================================

@app.get("/health")
def health():

    result = health_check()

    if result["status"] != "healthy":

        raise HTTPException(
            status_code=503,
            detail="Database health check failed."
        )

    return {
        "status": "healthy",
        "service": APP_NAME,
        "database": "connected"
    }


# ==================================================
# SYSTEM STATUS
# ==================================================

@app.get("/api/v1/system/status")
def system_status():

    result = health_check()

    if result["status"] != "healthy":

        raise HTTPException(
            status_code=503,
            detail="System health check failed."
        )

    return {
        "company": "AI Recruitment Company",
        "api_version": API_VERSION,
        "system_status": "operational",
        "database_status": "healthy",
        "registered_tables": len(result["summary"]) - 1,
        "database_schema_version": result["summary"]["schema_version"],
        "agent_execution": "not_yet_activated"
    }
