# -*- coding: utf-8 -*-
"""Health Check Router — CareerTwinAI REST API"""

from datetime import datetime
from fastapi import APIRouter
from backend.api.schemas import HealthResponse

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("", response_model=HealthResponse)
def get_health():
    """Service health check endpoint."""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        timestamp=datetime.utcnow().isoformat()
    )
