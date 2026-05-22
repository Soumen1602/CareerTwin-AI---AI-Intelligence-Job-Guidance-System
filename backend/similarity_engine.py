"""
Similarity Engine Module
Multi-factor job matching using semantic similarity + skill overlap + experience fit.
"""

import pandas as pd
import numpy as np
import streamlit as st
from sklearn.metrics.pairwise import cosine_similarity

from backend.embedding_engine import get_embedding
from backend.skill_extractor import extract_skills_from_text, get_skill_match_score


@st.cache_resource
def load_jobs():
    """Load precomputed job embeddings (cached)."""
    return pd.read_pickle("database/jobs_with_embeddings.pkl")


def match_jobs(resume_text, resume_skills=None, experience_years=0, top_n=10, category_filter=None):
    """
    Match resume against job database using multi-factor scoring.

    Scoring: 0.50 × Semantic + 0.30 × Skill Match + 0.20 × Experience Fit

    Args:
        resume_text: Raw resume text
        resume_skills: Pre-extracted skills (optional)
        experience_years: Years of experience
        top_n: Number of top matches to return
        category_filter: Filter by job category (optional)

    Returns:
        DataFrame with matched jobs and detailed scores
    """
    jobs = load_jobs().copy()

    # Filter by category if specified
    if category_filter and category_filter != "All Categories":
        jobs = jobs[jobs["category"] == category_filter].copy()

    if jobs.empty:
        return pd.DataFrame()

    # Generate resume embedding
    resume_embedding = get_embedding(resume_text)

    # Build master skill list from jobs
    master_skills = set()
    for skills_str in jobs["skills"]:
        for skill in skills_str.split(","):
            master_skills.add(skill.strip().lower())

    # Extract resume skills if not provided
    if resume_skills is None:
        resume_skills = extract_skills_from_text(resume_text, list(master_skills))

    resume_skills_set = set(s.lower().strip() for s in resume_skills)

    # Experience level mapping
    exp_level_map = {
        "Junior": (0, 2),
        "Mid": (2, 6),
        "Senior": (6, 12),
        "Lead": (10, 30),
    }

    scores = []
    skill_match_scores = []
    missing_skills_list = []
    extra_skills_list = []
    exp_fit_scores = []

    for _, row in jobs.iterrows():
        # 1. Semantic similarity
        job_embedding = row["embedding"]
        semantic_score = float(cosine_similarity(
            [resume_embedding], [job_embedding]
        )[0][0])

        # 2. Skill match
        job_skills = [s.strip().lower() for s in row["skills"].split(",")]
        skill_score, missing, extra = get_skill_match_score(resume_skills, job_skills)

        # 3. Experience fit
        job_level = row.get("experience_level", "Mid")
        exp_range = exp_level_map.get(job_level, (2, 6))
        if experience_years == 0:
            exp_fit = 0.5  # Neutral if unknown
        elif exp_range[0] <= experience_years <= exp_range[1]:
            exp_fit = 1.0
        elif experience_years < exp_range[0]:
            exp_fit = max(0.2, 1.0 - (exp_range[0] - experience_years) * 0.15)
        else:
            exp_fit = max(0.3, 1.0 - (experience_years - exp_range[1]) * 0.1)

        # Weighted final score
        final_score = (
            0.50 * semantic_score +
            0.30 * skill_score +
            0.20 * exp_fit
        )

        scores.append(final_score)
        skill_match_scores.append(skill_score)
        missing_skills_list.append(missing)
        extra_skills_list.append(extra)
        exp_fit_scores.append(exp_fit)

    jobs["match_score"] = scores
    jobs["semantic_score"] = [float(cosine_similarity([resume_embedding], [row["embedding"]])[0][0]) for _, row in jobs.iterrows()]
    jobs["skill_match_score"] = skill_match_scores
    jobs["experience_fit"] = exp_fit_scores
    jobs["missing_skills"] = missing_skills_list
    jobs["extra_skills"] = extra_skills_list

    # Sort by match score and return top N
    result = jobs.sort_values(by="match_score", ascending=False).head(top_n)

    return result.reset_index(drop=True)


def get_job_categories(jobs_df=None):
    """Get unique job categories from dataset."""
    if jobs_df is None:
        jobs_df = load_jobs()
    return ["All Categories"] + sorted(jobs_df["category"].unique().tolist())