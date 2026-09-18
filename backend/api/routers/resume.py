# -*- coding: utf-8 -*-
"""Resume Analytics Router — CareerTwinAI REST API"""

from fastapi import APIRouter, HTTPException, status
from typing import List

from backend.api.schemas import (
    ParseResumeTextRequest,
    ResumeProfileResponse,
    JobMatchRequest,
    JobMatchResponse,
    JobMatchItem,
    JDCompareRequest,
    JDCompareResponse,
    ATSScoreRequest,
    ATSScoreResponse,
    SalaryPredictRequest,
    SalaryPredictResponse,
    BulletAnalyzeRequest,
    BulletAnalyzeResponse,
    BulletItem,
)

from backend.skill_extractor import extract_skills_from_text, get_all_skills_flat
from backend.ner_extractor import extract_resume_profile
from backend.similarity_engine import match_jobs
from backend.jd_matcher import compare_resume_with_jd
from backend.scoring_engine import calculate_ats_score
from backend.salary_predictor import predict_salary
from backend.bullet_improver import analyze_bullets

router = APIRouter(prefix="/resume", tags=["Resume Analytics"])


@router.post("/parse", response_model=ResumeProfileResponse)
def parse_resume(request: ParseResumeTextRequest):
    """Extract structured profile, skills, education, and experience from resume text."""
    try:
        skills = extract_skills_from_text(request.resume_text, get_all_skills_flat())
        profile = extract_resume_profile(request.resume_text, skills)
        return ResumeProfileResponse(
            contact=profile.get("contact", {}),
            education=profile.get("education", {}),
            experience=profile.get("experience", {}),
            project_count=profile.get("project_count", 0),
            certifications=profile.get("certifications", []),
            skills=skills,
            experience_level=profile.get("experience_level", "Mid-Level"),
            word_count=profile.get("word_count", 0),
        )
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.post("/match", response_model=JobMatchResponse)
def match_resume_jobs(request: JobMatchRequest):
    """Execute 384-dim embedding cosine similarity & multi-factor job matching."""
    try:
        matched_df = match_jobs(
            resume_text=request.resume_text,
            resume_skills=request.skills,
            experience_years=request.experience_years or 0.0,
            top_n=request.top_n or 10,
            category_filter=request.category_filter
        )

        matches: List[JobMatchItem] = []
        if not matched_df.empty:
            for _, row in matched_df.iterrows():
                matches.append(
                    JobMatchItem(
                        title=str(row.get("title", "")),
                        category=str(row.get("category", "")),
                        experience_level=str(row.get("experience_level", "")),
                        skills=str(row.get("skills", "")),
                        match_score=float(row.get("match_score", 0.0)),
                        semantic_score=float(row.get("semantic_score", 0.0)),
                        skill_match_score=float(row.get("skill_match_score", 0.0)),
                        experience_fit=float(row.get("experience_fit", 0.0)),
                        missing_skills=list(row.get("missing_skills", [])),
                        salary_range=str(row.get("salary_range", "")) if row.get("salary_range") else None,
                    )
                )

        return JobMatchResponse(count=len(matches), matches=matches)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.post("/jd-compare", response_model=JDCompareResponse)
def compare_jd(request: JDCompareRequest):
    """Compare resume against custom job description with multi-dimensional scoring."""
    try:
        res = compare_resume_with_jd(request.resume_text, request.job_description)
        return JDCompareResponse(
            semantic_score=float(res["semantic_score"]),
            skill_match_ratio=float(res["skill_match_ratio"]),
            keyword_overlap=float(res["keyword_overlap"]),
            ats_score=int(res["ats_score"]),
            final_score=float(res["final_score"]),
            matched_skills=list(res["matched_skills"]),
            missing_skills=list(res["missing_skills"]),
            verdict_text=str(res["verdict_text"]),
            verdict_color=str(res["verdict_color"]),
        )
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.post("/ats-score", response_model=ATSScoreResponse)
def evaluate_ats(request: ATSScoreRequest):
    """Evaluate 7-dimension ATS compliance score."""
    try:
        res = calculate_ats_score(request.resume_text)
        return ATSScoreResponse(
            total_score=int(res["total_score"]),
            grade=str(res["grade"]),
            checks=dict(res["checks"]),
            word_count=int(res["word_count"]),
        )
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.post("/salary-predict", response_model=SalaryPredictResponse)
def predict_salary_endpoint(request: SalaryPredictRequest):
    """Predict expected salary range using trained XGBoost Regressor model."""
    try:
        res = predict_salary(request.skills, request.experience_years, request.category)
        return SalaryPredictResponse(
            predicted_low=int(res["predicted_low"]),
            predicted_high=int(res["predicted_high"]),
            predicted_mid=int(res["predicted_mid"]),
            level=str(res["level"]),
            category=str(res["category"]),
            feature_importance=dict(res["feature_importance"]),
            premium_skills=list(res["premium_skills"]),
            model=str(res["model"]),
        )
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.post("/bullet-analyze", response_model=BulletAnalyzeResponse)
def analyze_bullet_points(request: BulletAnalyzeRequest):
    """Analyze resume bullet points for STAR format compliance & generate improvements."""
    try:
        bullets_data = analyze_bullets(request.resume_text)
        bullet_items = [
            BulletItem(
                original=str(b["original"]),
                improved=str(b["improved"]),
                score=int(b["score"]),
                issues=list(b["issues"]),
            )
            for b in bullets_data
        ]
        avg_score = sum(b.score for b in bullet_items) / max(1, len(bullet_items))
        return BulletAnalyzeResponse(
            total_bullets=len(bullet_items),
            average_score=round(avg_score, 1),
            bullets=bullet_items,
        )
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
