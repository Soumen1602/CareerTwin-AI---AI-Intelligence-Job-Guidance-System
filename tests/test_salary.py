# -*- coding: utf-8 -*-
"""Unit tests for XGBoost salary prediction ML engine."""

import pytest
from backend.salary_predictor import load_salary_model, predict_salary


def test_load_salary_model():
    artifact = load_salary_model()
    assert artifact is not None
    assert "model" in artifact
    assert "r2_score" in artifact
    assert artifact["r2_score"] > 0.8  # Model R^2 should be high


def test_predict_salary_ml():
    skills = ["python", "pytorch", "kubernetes", "aws", "docker"]
    result = predict_salary(skills, experience_years=4.0, matched_category="ML Engineering")

    assert "predicted_low" in result
    assert "predicted_high" in result
    assert "predicted_mid" in result
    assert result["predicted_low"] < result["predicted_mid"] < result["predicted_high"]
    assert "XGBoost" in result["model"]
    assert isinstance(result["feature_importance"], dict)
    assert len(result["feature_importance"]) > 0


def test_predict_salary_junior_vs_senior():
    skills = ["python", "sql"]
    junior_res = predict_salary(skills, experience_years=1.0, matched_category="Software Engineering")
    senior_res = predict_salary(skills, experience_years=8.0, matched_category="Software Engineering")

    assert senior_res["predicted_mid"] > junior_res["predicted_mid"]
