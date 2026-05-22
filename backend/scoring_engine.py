"""
ATS Scoring Engine Module
Comprehensive Applicant Tracking System compatibility analysis.
"""

import re


def calculate_ats_score(resume_text):
    """
    Calculate comprehensive ATS compatibility score.
    Returns score (0-100) and detailed breakdown.
    """
    checks = {}
    total = 0

    # 1. Contact Information (15 pts)
    contact_score = 0
    has_email = bool(re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', resume_text))
    has_phone = bool(re.search(r'(?:\+?\d{1,3}[-.\s]?)?\(?\d{2,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}', resume_text))
    has_linkedin = bool(re.search(r'linkedin', resume_text, re.IGNORECASE))

    if has_email: contact_score += 5
    if has_phone: contact_score += 5
    if has_linkedin: contact_score += 5
    checks["Contact Information"] = {"score": contact_score, "max": 15,
        "details": f"Email: {'✅' if has_email else '❌'} | Phone: {'✅' if has_phone else '❌'} | LinkedIn: {'✅' if has_linkedin else '❌'}"}
    total += contact_score

    # 2. Section Headers (15 pts)
    section_score = 0
    essential_sections = {
        "Experience": bool(re.search(r'(?i)\b(experience|employment|work\s*history)\b', resume_text)),
        "Education": bool(re.search(r'(?i)\b(education|academic|qualification)\b', resume_text)),
        "Skills": bool(re.search(r'(?i)\b(skills|competenc|technologies)\b', resume_text)),
    }
    optional_sections = {
        "Summary": bool(re.search(r'(?i)\b(summary|objective|profile|about)\b', resume_text)),
        "Projects": bool(re.search(r'(?i)\b(projects?)\b', resume_text)),
    }

    for name, found in essential_sections.items():
        if found: section_score += 4
    for name, found in optional_sections.items():
        if found: section_score += 1.5

    checks["Section Structure"] = {"score": min(section_score, 15), "max": 15,
        "details": " | ".join([f"{k}: {'✅' if v else '❌'}" for k, v in {**essential_sections, **optional_sections}.items()])}
    total += min(section_score, 15)

    # 3. Action Verbs (15 pts)
    action_verbs = [
        "achieved","built","created","designed","developed","deployed",
        "engineered","established","implemented","improved","increased",
        "led","managed","optimized","reduced","launched","automated",
        "analyzed","delivered","architected","streamlined","spearheaded",
    ]
    found_verbs = [v for v in action_verbs if v in resume_text.lower()]
    verb_score = min(len(found_verbs) * 2, 15)
    checks["Action Verbs"] = {"score": verb_score, "max": 15,
        "details": f"Found {len(found_verbs)} action verbs: {', '.join(found_verbs[:8])}{'...' if len(found_verbs) > 8 else ''}"}
    total += verb_score

    # 4. Quantified Achievements (15 pts)
    metrics = re.findall(r'\b\d+[%+xX]?\b', resume_text)
    quant_score = min(len(metrics) * 3, 15)
    checks["Quantified Results"] = {"score": quant_score, "max": 15,
        "details": f"Found {len(metrics)} quantified metrics" + (" — Great!" if len(metrics) >= 5 else " — Add more numbers")}
    total += quant_score

    # 5. Keyword Density (15 pts)
    word_count = len(resume_text.split())
    tech_words = len(re.findall(r'(?i)\b(python|java|sql|aws|docker|machine\s*learning|data|api|cloud|tensorflow|react)\b', resume_text))
    density = tech_words / max(word_count, 1) * 100
    kw_score = min(int(density * 5), 15)
    checks["Keyword Density"] = {"score": kw_score, "max": 15,
        "details": f"Technical keyword density: {density:.1f}%"}
    total += kw_score

    # 6. Proper Length (10 pts)
    if 350 <= word_count <= 900:
        len_score = 10
        len_detail = f"{word_count} words — Optimal length ✅"
    elif 250 <= word_count <= 1200:
        len_score = 7
        len_detail = f"{word_count} words — Acceptable"
    elif word_count < 250:
        len_score = 3
        len_detail = f"{word_count} words — Too short ❌"
    else:
        len_score = 4
        len_detail = f"{word_count} words — Consider trimming"
    checks["Resume Length"] = {"score": len_score, "max": 10, "details": len_detail}
    total += len_score

    # 7. Formatting Quality (15 pts)
    fmt_score = 0
    no_tables = not bool(re.search(r'[|┃┆│]', resume_text))
    no_images_ref = not bool(re.search(r'(?i)\.(png|jpg|jpeg|gif|svg)', resume_text))
    has_bullets = bool(re.search(r'[•\-\*▪▸]', resume_text))
    consistent_dates = bool(re.search(r'(20\d{2}|19\d{2})', resume_text))

    if no_tables: fmt_score += 4
    if no_images_ref: fmt_score += 3
    if has_bullets: fmt_score += 4
    if consistent_dates: fmt_score += 4
    checks["ATS-Friendly Format"] = {"score": min(fmt_score, 15), "max": 15,
        "details": f"No tables: {'✅' if no_tables else '❌'} | Bullets: {'✅' if has_bullets else '❌'} | Dates: {'✅' if consistent_dates else '❌'}"}
    total += min(fmt_score, 15)

    # Grade
    total = min(round(total), 100)
    if total >= 85: grade = "A+"
    elif total >= 75: grade = "A"
    elif total >= 65: grade = "B"
    elif total >= 50: grade = "C"
    else: grade = "D"

    return {
        "total_score": total,
        "grade": grade,
        "checks": checks,
        "word_count": word_count,
    }