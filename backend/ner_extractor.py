"""
NER Extractor Module
Named Entity Recognition for extracting structured information from resumes.
Uses regex patterns and spaCy for intelligent entity extraction.
"""

import re


def extract_contact_info(text):
    """Extract contact information from resume text."""
    contact = {}

    # Email
    email_match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    if email_match:
        contact["email"] = email_match.group()

    # Phone
    phone_match = re.search(
        r"(?:\+?\d{1,3}[-.\s]?)?\(?\d{2,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}",
        text
    )
    if phone_match:
        contact["phone"] = phone_match.group()

    # LinkedIn
    linkedin_match = re.search(
        r"(?:linkedin\.com/in/|linkedin:\s*)([\w-]+)",
        text, re.IGNORECASE
    )
    if linkedin_match:
        contact["linkedin"] = linkedin_match.group()

    # GitHub
    github_match = re.search(
        r"(?:github\.com/|github:\s*)([\w-]+)",
        text, re.IGNORECASE
    )
    if github_match:
        contact["github"] = github_match.group()

    # Name (usually first non-empty line)
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    if lines:
        first_line = lines[0]
        # Check if it looks like a name (not a section header, not too long)
        if len(first_line.split()) <= 5 and not re.match(r"(?i)(resume|cv|curriculum)", first_line):
            contact["name"] = first_line

    return contact


def extract_education(text):
    """Extract education details from resume text."""
    education = []

    # Common degree patterns
    degree_patterns = [
        r"(?i)(ph\.?d\.?|doctor(?:ate)?)\s+(?:of|in)\s+([^\n,;]+)",
        r"(?i)(master(?:'s)?|m\.?s\.?|m\.?sc\.?|m\.?tech\.?|mba|m\.?a\.?)\s+(?:of|in)?\s*([^\n,;]+)",
        r"(?i)(bachelor(?:'s)?|b\.?s\.?|b\.?sc\.?|b\.?tech\.?|b\.?e\.?|b\.?a\.?|b\.?com\.?)\s+(?:of|in)?\s*([^\n,;]+)",
        r"(?i)(diploma|associate(?:'s)?)\s+(?:of|in)?\s*([^\n,;]+)",
    ]

    for pattern in degree_patterns:
        matches = re.finditer(pattern, text)
        for match in matches:
            degree = match.group(1).strip()
            field = match.group(2).strip() if match.group(2) else ""
            # Clean up field
            field = re.sub(r"\s{2,}", " ", field)
            field = field[:80]  # Limit length
            education.append({
                "degree": degree,
                "field": field,
                "raw": match.group().strip()
            })

    # Also look for university/college names
    institution_patterns = [
        r"(?i)(university|college|institute|school)\s+of\s+[\w\s]+",
        r"(?i)[\w\s]+(university|college|institute|school)",
        r"(?i)(IIT|NIT|BITS|MIT|Stanford|Harvard|CMU|Berkeley|Oxford|Cambridge)\b[\w\s]*",
    ]

    institutions = []
    for pattern in institution_patterns:
        matches = re.finditer(pattern, text)
        for match in matches:
            institutions.append(match.group().strip()[:80])

    return {
        "degrees": education,
        "institutions": list(set(institutions))[:5]  # Limit to top 5
    }


def extract_experience(text):
    """Extract work experience details from resume text."""
    experience = {
        "years": 0,
        "companies": [],
        "roles": [],
    }

    # Extract years of experience
    year_patterns = [
        r"(\d+)\+?\s*(?:years?|yrs?)\s*(?:of)?\s*(?:experience|exp\.?)",
        r"(?:experience|exp\.?)\s*(?:of)?\s*(\d+)\+?\s*(?:years?|yrs?)",
    ]

    for pattern in year_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            experience["years"] = int(match.group(1))
            break

    # If no explicit mention, estimate from date ranges
    if experience["years"] == 0:
        date_ranges = re.findall(
            r"(20\d{2})\s*[-–—to]+\s*(20\d{2}|present|current|ongoing)",
            text, re.IGNORECASE
        )
        total_years = 0
        for start, end in date_ranges:
            start_year = int(start)
            end_year = 2026 if end.lower() in ["present", "current", "ongoing"] else int(end)
            total_years += max(0, end_year - start_year)
        experience["years"] = min(total_years, 30)  # Cap at 30

    # Extract job titles / roles
    role_patterns = [
        r"(?i)((?:senior|junior|lead|principal|staff|intern|associate|head|chief|vp|director|manager)\s+)?"
        r"(data\s+scientist|data\s+analyst|data\s+engineer|machine\s+learning\s+engineer|"
        r"software\s+engineer|backend\s+developer|frontend\s+developer|full\s+stack\s+developer|"
        r"devops\s+engineer|cloud\s+engineer|ai\s+engineer|ml\s+engineer|"
        r"product\s+manager|project\s+manager|research\s+scientist|"
        r"business\s+analyst|solutions\s+architect|technical\s+lead|"
        r"web\s+developer|mobile\s+developer|qa\s+engineer|"
        r"nlp\s+engineer|computer\s+vision\s+engineer|"
        r"database\s+administrator|system\s+administrator|"
        r"cybersecurity\s+analyst|security\s+engineer)",
    ]

    for pattern in role_patterns:
        matches = re.finditer(pattern, text, re.IGNORECASE)
        for match in matches:
            role = match.group().strip()
            if role and role not in experience["roles"]:
                experience["roles"].append(role)

    return experience


def extract_projects(text):
    """Count and identify projects from resume text."""
    project_indicators = [
        r"(?i)project\s*[:–—-]?\s*(.+)",
        r"(?i)•\s*(.+?)(?:[-–—]|$)",
        r"(?i)\d+\.\s*(.+?)(?:[-–—]|$)",
    ]

    projects = []
    for pattern in project_indicators:
        matches = re.finditer(pattern, text)
        for match in matches:
            project_name = match.group(1).strip()[:100]
            if len(project_name) > 5 and project_name not in projects:
                projects.append(project_name)

    # Estimate project count from section
    project_section_match = re.search(
        r"(?i)projects?\s*\n([\s\S]*?)(?=\n[A-Z][A-Z\s]+\n|\Z)",
        text
    )
    if project_section_match:
        section_text = project_section_match.group(1)
        bullet_count = len(re.findall(r"(?m)^[\s]*[•\-\*▪▸]\s", section_text))
        if bullet_count > len(projects):
            return max(bullet_count, len(projects))

    return max(len(projects), 0)


def extract_certifications(text):
    """Extract certifications from resume text."""
    cert_patterns = [
        r"(?i)(aws\s+(?:certified|solutions?\s+architect|developer|sysops|devops|data)[\w\s]*)",
        r"(?i)(google\s+(?:cloud|professional|associate)[\w\s]*(?:certificate|certified)?)",
        r"(?i)(azure\s+(?:fundamentals|administrator|developer|solutions?\s+architect|data)[\w\s]*)",
        r"(?i)(tensorflow\s+(?:developer\s+)?certificate)",
        r"(?i)((?:pmp|prince2|csm|scrum\s+master|six\s+sigma|itil|cissp|ceh|comptia)[\w\s]*)",
        r"(?i)((?:deep\s+learning|machine\s+learning|data\s+science)\s+(?:specialization|certificate|certified)[\w\s]*)",
        r"(?i)(coursera|udemy|edx|udacity)\s+[\w\s]+(?:certificate|certification|nanodegree)",
    ]

    certs = []
    for pattern in cert_patterns:
        matches = re.finditer(pattern, text)
        for match in matches:
            cert = match.group().strip()[:100]
            if cert and cert not in certs:
                certs.append(cert)

    return certs


def extract_resume_profile(text, skills=None):
    """
    Extract a complete resume profile with all entities.
    Returns a structured dict with all extracted information.
    """
    profile = {
        "contact": extract_contact_info(text),
        "education": extract_education(text),
        "experience": extract_experience(text),
        "project_count": extract_projects(text),
        "certifications": extract_certifications(text),
        "skills": skills or [],
        "raw_text_length": len(text),
        "word_count": len(text.split()),
    }

    # Determine experience level
    years = profile["experience"]["years"]
    if years <= 1:
        profile["experience_level"] = "Entry Level"
    elif years <= 3:
        profile["experience_level"] = "Junior"
    elif years <= 6:
        profile["experience_level"] = "Mid-Level"
    elif years <= 10:
        profile["experience_level"] = "Senior"
    else:
        profile["experience_level"] = "Lead/Principal"

    return profile
