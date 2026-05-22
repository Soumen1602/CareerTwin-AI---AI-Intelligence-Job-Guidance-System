"""
JD Matcher Module
Enhanced Resume vs Job Description comparison with ATS compatibility scoring.
"""

import re
from sklearn.metrics.pairwise import cosine_similarity
from backend.embedding_engine import get_embedding
from backend.skill_extractor import extract_skills_from_text, get_all_skills_flat, categorize_skills


def compare_resume_with_jd(resume_text, job_description):
    """
    Compare resume against a custom job description with multi-dimensional analysis.

    Returns:
        Dict with semantic_score, skill_match_ratio, final_score,
        missing_skills, matched_skills, keyword_density, ats_score, etc.
    """
    # 1. Semantic Similarity via embeddings
    resume_embedding = get_embedding(resume_text)
    jd_embedding = get_embedding(job_description)

    semantic_similarity = float(cosine_similarity(
        [resume_embedding], [jd_embedding]
    )[0][0])

    # 2. Skill extraction from both texts
    all_skills = get_all_skills_flat()

    resume_skills = extract_skills_from_text(resume_text, all_skills)
    jd_skills = extract_skills_from_text(job_description, all_skills)

    resume_set = set(s.lower() for s in resume_skills)
    jd_set = set(s.lower() for s in jd_skills)

    matched_skills = sorted(list(resume_set & jd_set))
    missing_skills = sorted(list(jd_set - resume_set))
    extra_skills = sorted(list(resume_set - jd_set))

    skill_match_ratio = len(matched_skills) / len(jd_set) if jd_set else 0

    # 3. Keyword density analysis
    jd_words = set(re.findall(r'\b[a-zA-Z]{3,}\b', job_description.lower()))
    resume_words = set(re.findall(r'\b[a-zA-Z]{3,}\b', resume_text.lower()))
    keyword_overlap = len(jd_words & resume_words) / len(jd_words) if jd_words else 0

    # 4. ATS compatibility score
    ats_score = calculate_ats_compatibility(resume_text, job_description, matched_skills, missing_skills)

    # 5. Final weighted score
    final_score = (
        0.40 * semantic_similarity +
        0.30 * skill_match_ratio +
        0.15 * keyword_overlap +
        0.15 * (ats_score / 100)
    )

    # 6. Categorize skills
    matched_categorized = categorize_skills(matched_skills)
    missing_categorized = categorize_skills(missing_skills)

    # 7. Generate verdict
    final_percent = final_score * 100
    if final_percent >= 80:
        verdict = "excellent"
        verdict_text = "🟢 Excellent Match — You're a strong candidate!"
        verdict_color = "#10b981"
    elif final_percent >= 65:
        verdict = "strong"
        verdict_text = "🟢 Strong Fit — Minor gaps to address"
        verdict_color = "#22c55e"
    elif final_percent >= 50:
        verdict = "moderate"
        verdict_text = "🟡 Moderate Fit — Some key skills missing"
        verdict_color = "#f59e0b"
    elif final_percent >= 35:
        verdict = "weak"
        verdict_text = "🟠 Weak Fit — Significant upskilling needed"
        verdict_color = "#f97316"
    else:
        verdict = "poor"
        verdict_text = "🔴 Poor Match — Consider other roles"
        verdict_color = "#ef4444"

    return {
        "semantic_score": semantic_similarity,
        "skill_match_ratio": skill_match_ratio,
        "keyword_overlap": keyword_overlap,
        "ats_score": ats_score,
        "final_score": final_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "extra_skills": extra_skills,
        "matched_categorized": matched_categorized,
        "missing_categorized": missing_categorized,
        "jd_skill_count": len(jd_set),
        "resume_skill_count": len(resume_set),
        "verdict": verdict,
        "verdict_text": verdict_text,
        "verdict_color": verdict_color,
    }


def calculate_ats_compatibility(resume_text, jd_text, matched_skills, missing_skills):
    """
    Calculate ATS (Applicant Tracking System) compatibility score.
    Checks format quality, keyword presence, and structure.
    """
    score = 0
    max_score = 100

    # 1. Skill keyword match (40 pts)
    total_skills = len(matched_skills) + len(missing_skills)
    if total_skills > 0:
        score += int(40 * len(matched_skills) / total_skills)

    # 2. Contact info presence (10 pts)
    has_email = bool(re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', resume_text))
    has_phone = bool(re.search(r'(?:\+?\d{1,3}[-.\s]?)?\(?\d{2,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}', resume_text))
    score += 5 if has_email else 0
    score += 5 if has_phone else 0

    # 3. Section structure (15 pts)
    sections = ["experience", "education", "skills", "projects", "summary"]
    for section in sections:
        if re.search(rf'\b{section}\b', resume_text, re.IGNORECASE):
            score += 3

    # 4. Quantified achievements (15 pts)
    numbers = re.findall(r'\b\d+[%+]?\b', resume_text)
    quantified = min(len(numbers), 5)
    score += quantified * 3

    # 5. Action verbs (10 pts)
    action_verbs = [
        "developed", "built", "designed", "implemented", "created",
        "led", "managed", "optimized", "improved", "analyzed",
        "deployed", "automated", "engineered", "architected", "reduced",
        "increased", "achieved", "delivered", "launched", "established",
    ]
    verb_count = sum(1 for v in action_verbs if v in resume_text.lower())
    score += min(verb_count * 2, 10)

    # 6. Proper length (10 pts)
    word_count = len(resume_text.split())
    if 300 <= word_count <= 1200:
        score += 10
    elif 200 <= word_count <= 1500:
        score += 5

    return min(score, max_score)