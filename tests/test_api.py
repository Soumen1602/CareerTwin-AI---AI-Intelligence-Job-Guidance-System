# -*- coding: utf-8 -*-
"""Integration tests for FastAPI REST API endpoints."""

import pytest
from fastapi.testclient import TestClient
from backend.api.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["version"] == "1.0.0"


def test_resume_parse_endpoint():
    payload = {
        "resume_text": "John Doe\nSoftware Engineer with Python, FastAPI, and PostgreSQL skills. B.S. in Computer Science."
    }
    response = client.post("/api/v1/resume/parse", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "skills" in data
    assert "contact" in data
    assert "python" in [s.lower() for s in data["skills"]]


def test_job_match_endpoint():
    payload = {
        "resume_text": "Data Scientist experienced in Python, Machine Learning, TensorFlow, SQL, and Pandas.",
        "skills": ["python", "machine learning", "tensorflow"],
        "experience_years": 3.0,
        "top_n": 5
    }
    response = client.post("/api/v1/resume/match", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "matches" in data
    assert data["count"] > 0
    assert "match_score" in data["matches"][0]


def test_ats_score_endpoint():
    payload = {
        "resume_text": "John Doe john@example.com (555) 123-4567\nExperience\nDeveloped Python applications resulting in 25% performance improvement.\nEducation\nB.S. Computer Science\nSkills\nPython, Docker, SQL"
    }
    response = client.post("/api/v1/resume/ats-score", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "total_score" in data
    assert "grade" in data
    assert data["total_score"] > 0


def test_salary_predict_endpoint():
    payload = {
        "skills": ["python", "pytorch", "kubernetes"],
        "experience_years": 4.0,
        "category": "ML Engineering"
    }
    response = client.post("/api/v1/resume/salary-predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "predicted_mid" in data
    assert "XGBoost" in data["model"]


def test_auth_register_login_endpoints():
    import uuid
    unique_user = f"testuser_{uuid.uuid4().hex[:6]}"
    reg_payload = {"username": unique_user, "password": "TestPassword123!"}

    # Test Register
    reg_res = client.post("/api/v1/auth/register", json=reg_payload)
    assert reg_res.status_code == 200
    assert reg_res.json()["success"] is True

    # Test Login
    login_res = client.post("/api/v1/auth/login", json=reg_payload)
    assert login_res.status_code == 200
    assert login_res.json()["success"] is True
