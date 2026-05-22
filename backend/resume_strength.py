"""
Resume Strength Analyzer Module
Multi-dimensional resume quality scoring with actionable improvement tips.
"""
import re
from backend.skill_extractor import extract_skills_from_text, get_all_skills_flat, categorize_skills


def calculate_resume_strength(resume_text, profile=None):
    """Calculate multi-dimensional resume strength score."""
    text_lower = resume_text.lower()
    all_skills = get_all_skills_flat()
    skills = extract_skills_from_text(resume_text, all_skills)
    skill_count = len(skills)

    # SKILL SCORE (30%)
    if skill_count >= 20: skill_score = 100
    elif skill_count >= 15: skill_score = 90
    elif skill_count >= 10: skill_score = 75
    elif skill_count >= 5: skill_score = 55
    elif skill_count >= 3: skill_score = 35
    else: skill_score = 15

    # EXPERIENCE SCORE (25%)
    exp_years = 0
    if profile and "experience" in profile:
        exp_years = profile["experience"].get("years", 0)
    else:
        match = re.search(r'(\d+)\+?\s*(?:years?|yrs?)', text_lower)
        if match: exp_years = int(match.group(1))

    exp_indicators = len(re.findall(
        r'(?i)(worked|developed|managed|led|built|designed|implemented|created|responsible|maintained)', resume_text))

    if exp_years >= 5: experience_score = 95
    elif exp_years >= 3: experience_score = 80
    elif exp_years >= 1: experience_score = 60
    else: experience_score = max(20, min(exp_indicators * 5, 50))

    # EDUCATION SCORE (15%)
    edu_score = 20
    if re.search(r'(?i)(ph\.?d|doctorate)', resume_text): edu_score = 100
    elif re.search(r'(?i)(master|m\.?s\.?|m\.?sc|m\.?tech|mba)', resume_text): edu_score = 85
    elif re.search(r'(?i)(bachelor|b\.?s\.?|b\.?sc|b\.?tech|b\.?e\.?|b\.?a\.?)', resume_text): edu_score = 65
    elif re.search(r'(?i)(diploma|associate)', resume_text): edu_score = 45
    if re.search(r'(?i)(IIT|NIT|BITS|MIT|Stanford|Harvard|CMU|Berkeley)', resume_text):
        edu_score = min(100, edu_score + 15)

    # PROJECT SCORE (15%)
    project_indicators = len(re.findall(
        r'(?i)(project|built|developed|created|designed|implemented|deployed|launched)', resume_text))
    if project_indicators >= 8: project_score = 95
    elif project_indicators >= 5: project_score = 75
    elif project_indicators >= 3: project_score = 55
    elif bool(re.search(r'(?i)\bprojects?\b', resume_text)): project_score = 40
    else: project_score = 15

    # CERTIFICATION SCORE (10%)
    cert_patterns = [r'(?i)certif', r'(?i)aws\s+certified', r'(?i)google\s+(?:cloud\s+)?certified',
        r'(?i)azure', r'(?i)pmp|scrum', r'(?i)tensorflow\s+.*cert', r'(?i)coursera|udemy|edx']
    cert_count = sum(1 for p in cert_patterns if re.search(p, resume_text))
    if cert_count >= 4: cert_score = 100
    elif cert_count >= 2: cert_score = 75
    elif cert_count >= 1: cert_score = 50
    else: cert_score = 10

    # FORMAT QUALITY SCORE (5%)
    word_count = len(resume_text.split())
    has_structure = bool(re.search(r'(?i)(experience|education|skills|projects)', resume_text))
    has_numbers = len(re.findall(r'\b\d+[%+]?\b', resume_text)) >= 3
    has_action_verbs = len(re.findall(
        r'(?i)\b(achieved|improved|reduced|increased|developed|built|led|managed|optimized|automated)\b', resume_text)) >= 3
    format_score = 20
    if 300 <= word_count <= 1200: format_score += 20
    if has_structure: format_score += 20
    if has_numbers: format_score += 20
    if has_action_verbs: format_score += 20

    # FINAL SCORE
    final_score = 0.30*skill_score + 0.25*experience_score + 0.15*edu_score + 0.15*project_score + 0.10*cert_score + 0.05*format_score

    # TIPS
    tips = []
    if skill_score < 60:
        tips.append({"category":"Skills","priority":"High","icon":"🔧",
            "tip":f"Only {skill_count} skills detected. Add more relevant technical skills (aim for 15+).",
            "action":"List all tools, languages, frameworks, and methodologies you've used."})
    if experience_score < 50:
        tips.append({"category":"Experience","priority":"High","icon":"💼",
            "tip":"Work experience section needs strengthening.",
            "action":"Use action verbs and quantify achievements (e.g., 'reduced latency by 40%')."})
    if edu_score < 50:
        tips.append({"category":"Education","priority":"Medium","icon":"🎓",
            "tip":"Education section could be more prominent.",
            "action":"Include degree name, institution, graduation year, and relevant coursework."})
    if project_score < 50:
        tips.append({"category":"Projects","priority":"High","icon":"🚀",
            "tip":"Add more project details to demonstrate practical skills.",
            "action":"Include 3-5 projects with tech stack, your role, and measurable impact."})
    if cert_score < 40:
        tips.append({"category":"Certifications","priority":"Medium","icon":"📜",
            "tip":"No certifications detected. Industry certifications boost credibility.",
            "action":"Consider AWS, Google Cloud, Azure, or domain-specific certifications."})
    if format_score < 60:
        tips.append({"category":"Format","priority":"Medium","icon":"📝",
            "tip":"Resume format could be improved for ATS compatibility.",
            "action":"Use clear section headers, bullet points, and keep to 1-2 pages."})
    if word_count < 250:
        tips.append({"category":"Length","priority":"High","icon":"📏",
            "tip":f"Resume seems too short ({word_count} words). Aim for 400-800 words.",
            "action":"Expand on your experience, projects, and skills."})
    if not tips:
        tips.append({"category":"Overall","priority":"Low","icon":"✨",
            "tip":"Your resume looks great! Keep it updated.",
            "action":"Regularly update with new projects, skills, and certifications."})

    # GRADE
    if final_score >= 85: grade, grade_text, grade_color = "A+", "Outstanding", "#10b981"
    elif final_score >= 75: grade, grade_text, grade_color = "A", "Excellent", "#22c55e"
    elif final_score >= 65: grade, grade_text, grade_color = "B+", "Very Good", "#84cc16"
    elif final_score >= 55: grade, grade_text, grade_color = "B", "Good", "#eab308"
    elif final_score >= 45: grade, grade_text, grade_color = "C", "Average", "#f59e0b"
    elif final_score >= 35: grade, grade_text, grade_color = "D", "Below Average", "#f97316"
    else: grade, grade_text, grade_color = "F", "Needs Improvement", "#ef4444"

    return {
        "skill_score": round(skill_score, 1), "experience_score": round(experience_score, 1),
        "education_score": round(edu_score, 1), "project_score": round(project_score, 1),
        "certification_score": round(cert_score, 1), "format_score": round(format_score, 1),
        "final_score": round(final_score, 1),
        "grade": grade, "grade_text": grade_text, "grade_color": grade_color,
        "tips": tips, "skill_count": skill_count, "experience_years": exp_years,
        "word_count": word_count, "skills_found": skills,
        "skills_categorized": categorize_skills(skills),
    }