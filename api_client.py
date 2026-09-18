# -*- coding: utf-8 -*-
"""
API Client Module — CareerTwinAI
HTTP REST API Client wrapping FastAPI backend service with graceful in-process fallbacks.
"""

import os
import requests

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000/api/v1")
TIMEOUT_SECONDS = 5


def is_backend_online() -> bool:
    """Check if FastAPI REST API backend service is online."""
    try:
        res = requests.get(f"{API_BASE_URL}/health", timeout=2)
        return res.status_code == 200 and res.json().get("status") == "healthy"
    except Exception:
        return False


# ==================== RESUME ANALYTICS API CALLS ====================

def parse_resume_api(resume_text: str) -> dict:
    """Request resume profile extraction via REST API or direct fallback."""
    if is_backend_online():
        try:
            res = requests.post(f"{API_BASE_URL}/resume/parse", json={"resume_text": resume_text}, timeout=TIMEOUT_SECONDS)
            if res.status_code == 200:
                return res.json()
        except Exception:
            pass

    # Direct fallback
    from backend.skill_extractor import extract_skills_from_text, get_all_skills_flat
    from backend.ner_extractor import extract_resume_profile
    skills = extract_skills_from_text(resume_text, get_all_skills_flat())
    return extract_resume_profile(resume_text, skills)


def match_jobs_api(resume_text: str, skills=None, experience_years: float = 0.0, top_n: int = 10, category_filter: str = "All Categories"):
    """Request 384-dim embedding job matching via REST API or direct fallback."""
    if is_backend_online():
        try:
            payload = {
                "resume_text": resume_text,
                "skills": skills or [],
                "experience_years": float(experience_years),
                "top_n": int(top_n),
                "category_filter": category_filter,
            }
            res = requests.post(f"{API_BASE_URL}/resume/match", json=payload, timeout=TIMEOUT_SECONDS)
            if res.status_code == 200:
                import pandas as pd
                matches = res.json().get("matches", [])
                return pd.DataFrame(matches)
        except Exception:
            pass

    # Direct fallback
    from backend.similarity_engine import match_jobs
    return match_jobs(resume_text, skills, experience_years, top_n, category_filter)


def compare_jd_api(resume_text: str, job_description: str) -> dict:
    """Compare resume against custom JD via REST API or direct fallback."""
    if is_backend_online():
        try:
            res = requests.post(f"{API_BASE_URL}/resume/jd-compare", json={"resume_text": resume_text, "job_description": job_description}, timeout=TIMEOUT_SECONDS)
            if res.status_code == 200:
                return res.json()
        except Exception:
            pass

    from backend.jd_matcher import compare_resume_with_jd
    return compare_resume_with_jd(resume_text, job_description)


def calculate_ats_api(resume_text: str) -> dict:
    """Evaluate ATS compatibility score via REST API or direct fallback."""
    if is_backend_online():
        try:
            res = requests.post(f"{API_BASE_URL}/resume/ats-score", json={"resume_text": resume_text}, timeout=TIMEOUT_SECONDS)
            if res.status_code == 200:
                return res.json()
        except Exception:
            pass

    from backend.scoring_engine import calculate_ats_score
    return calculate_ats_score(resume_text)


def predict_salary_api(skills: list, experience_years: float, category: str = "Software Engineering") -> dict:
    """Predict salary using trained XGBoost Regressor via REST API or direct fallback."""
    if is_backend_online():
        try:
            payload = {
                "skills": skills,
                "experience_years": float(experience_years),
                "category": category,
            }
            res = requests.post(f"{API_BASE_URL}/resume/salary-predict", json=payload, timeout=TIMEOUT_SECONDS)
            if res.status_code == 200:
                return res.json()
        except Exception:
            pass

    from backend.salary_predictor import predict_salary
    return predict_salary(skills, experience_years, category)


def analyze_bullets_api(resume_text: str) -> list:
    """Analyze STAR bullet points via REST API or direct fallback."""
    if is_backend_online():
        try:
            res = requests.post(f"{API_BASE_URL}/resume/bullet-analyze", json={"resume_text": resume_text}, timeout=TIMEOUT_SECONDS)
            if res.status_code == 200:
                return res.json().get("bullets", [])
        except Exception:
            pass

    from backend.bullet_improver import analyze_bullets
    return analyze_bullets(resume_text)
