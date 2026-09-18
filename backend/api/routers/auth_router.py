# -*- coding: utf-8 -*-
"""Authentication Router — CareerTwinAI REST API"""

from fastapi import APIRouter, HTTPException, status
from typing import List

from backend.api.schemas import (
    UserRegisterRequest,
    UserLoginRequest,
    AuthResponse,
    AnalysisRecord,
)
from backend.auth import register_user, authenticate_user, get_history

router = APIRouter(prefix="/auth", tags=["Authentication & History"])


@router.post("/register", response_model=AuthResponse)
def register(request: UserRegisterRequest):
    """Register a new user account with bcrypt password security."""
    success, msg = register_user(request.username, request.password)
    if not success:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=msg)
    return AuthResponse(success=True, message=msg, username=request.username)


@router.post("/login", response_model=AuthResponse)
def login(request: UserLoginRequest):
    """Authenticate user credentials against relational database."""
    auth_ok = authenticate_user(request.username, request.password)
    if not auth_ok:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    return AuthResponse(
        success=True,
        message="Login successful",
        username=request.username
    )


@router.get("/history/{username}", response_model=List[AnalysisRecord])
def get_user_history(username: str):
    """Get evaluation history records for a registered user."""
    history = get_history(username)
    return [
        AnalysisRecord(
            filename=h.get("filename", "resume.pdf"),
            date=h.get("date", ""),
            ats_score=h.get("ats_score", 0),
            grade=h.get("grade", "B"),
            skills_count=h.get("skills_count", 0)
        )
        for h in history
    ]
