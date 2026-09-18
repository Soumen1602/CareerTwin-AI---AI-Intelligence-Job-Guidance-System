# -*- coding: utf-8 -*-
"""Unit tests for sentence embeddings & semantic job matching engine."""

import pytest
import numpy as np
from backend.embedding_engine import get_embedding, cosine_sim
from backend.similarity_engine import load_jobs, match_jobs


def test_embedding_generation():
    text = "Machine Learning Engineer with PyTorch and Python experience"
    embedding = get_embedding(text)
    assert isinstance(embedding, np.ndarray)
    assert embedding.shape[0] == 384  # all-MiniLM-L6-v2 dimension


def test_cosine_similarity():
    v1 = get_embedding("Python Machine Learning")
    v2 = get_embedding("Python Deep Learning")
    sim = cosine_sim(v1, v2)
    assert 0.0 <= sim <= 1.0
    assert sim > 0.6  # Semantically similar texts should have high similarity


def test_load_jobs():
    jobs_df = load_jobs()
    assert not jobs_df.empty
    assert "title" in jobs_df.columns
    assert "skills" in jobs_df.columns
    assert "embedding" in jobs_df.columns


def test_match_jobs():
    resume_text = "Experienced Data Scientist skilled in Python, Machine Learning, TensorFlow, SQL, and Pandas."
    skills = ["python", "machine learning", "tensorflow", "sql", "pandas"]
    top_matches = match_jobs(resume_text, resume_skills=skills, experience_years=4, top_n=5)

    assert not top_matches.empty
    assert len(top_matches) <= 5
    assert "match_score" in top_matches.columns
    assert "semantic_score" in top_matches.columns
    assert "skill_match_score" in top_matches.columns

    top_score = top_matches.iloc[0]["match_score"]
    assert 0.0 <= top_score <= 1.0
