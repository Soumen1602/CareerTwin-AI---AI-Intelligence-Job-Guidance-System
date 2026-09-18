# -*- coding: utf-8 -*-
"""
Pydantic API Schemas — CareerTwinAI
Strict validation schemas for FastAPI REST endpoints.
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field


# ==================== GENERAL & HEALTH SCHEMAS ====================

class HealthResponse(BaseModel):
    status: str = Field(..., json_schema_extra={"example": "healthy"})
    version: str = Field(..., json_schema_extra={"example": "1.0.0"})
    timestamp: str


# ==================== RESUME ANALYTICS SCHEMAS ====================

class ParseResumeTextRequest(BaseModel):
    resume_text: str = Field(..., min_length=10, description="Raw text extracted from resume")


class SkillExtractionResponse(BaseModel):
    skills: List[str]
    categorized_skills: Dict[str, List[str]]
    total_count: int


class ResumeProfileResponse(BaseModel):
    contact: Dict[str, Any]
    education: Dict[str, Any]
    experience: Dict[str, Any]
    project_count: int
    certifications: List[str]
    skills: List[str]
    experience_level: str
    word_count: int


class JobMatchRequest(BaseModel):
    resume_text: str = Field(..., min_length=10)
    skills: Optional[List[str]] = None
    experience_years: Optional[float] = 0.0
    top_n: Optional[int] = 10
    category_filter: Optional[str] = "All Categories"


class JobMatchItem(BaseModel):
    title: str
    category: str
    experience_level: str
    skills: str
    match_score: float
    semantic_score: float
    skill_match_score: float
    experience_fit: float
    missing_skills: List[str]
    salary_range: Optional[str] = None


class JobMatchResponse(BaseModel):
    count: int
    matches: List[JobMatchItem]


class JDCompareRequest(BaseModel):
    resume_text: str = Field(..., min_length=10)
    job_description: str = Field(..., min_length=20)


class JDCompareResponse(BaseModel):
    semantic_score: float
    skill_match_ratio: float
    keyword_overlap: float
    ats_score: int
    final_score: float
    matched_skills: List[str]
    missing_skills: List[str]
    verdict_text: str
    verdict_color: str


class ATSScoreRequest(BaseModel):
    resume_text: str = Field(..., min_length=10)


class ATSScoreResponse(BaseModel):
    total_score: int
    grade: str
    checks: Dict[str, Any]
    word_count: int


class SalaryPredictRequest(BaseModel):
    skills: List[str]
    experience_years: float = Field(default=0.0, ge=0.0, le=50.0)
    category: Optional[str] = "Software Engineering"


class SalaryPredictResponse(BaseModel):
    predicted_low: int
    predicted_high: int
    predicted_mid: int
    level: str
    category: str
    feature_importance: Dict[str, float]
    premium_skills: List[Dict[str, Any]]
    model: str


class BulletAnalyzeRequest(BaseModel):
    resume_text: str = Field(..., min_length=10)


class BulletItem(BaseModel):
    original: str
    improved: str
    score: int
    issues: List[str]


class BulletAnalyzeResponse(BaseModel):
    total_bullets: int
    average_score: float
    bullets: List[BulletItem]


# ==================== AUTHENTICATION SCHEMAS ====================

class UserRegisterRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6)


class UserLoginRequest(BaseModel):
    username: str
    password: str


class AuthResponse(BaseModel):
    success: bool
    message: str
    username: Optional[str] = None


class AnalysisRecord(BaseModel):
    filename: str
    date: str
    ats_score: int
    grade: str
    skills_count: int
