"""
Resume Parser Module
Extracts text from PDF and DOCX files with section detection.
"""

import re
import pdfplumber
from docx import Document


def extract_text(file):
    """Extract raw text from uploaded PDF or DOCX file."""
    if file.name.endswith(".pdf"):
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text.strip()

    elif file.name.endswith(".docx"):
        doc = Document(file)
        return "\n".join([para.text for para in doc.paragraphs if para.text.strip()])

    return ""


def detect_sections(text):
    """
    Detect common resume sections from text.
    Returns a dict mapping section names to their content.
    """
    section_patterns = {
        "contact": r"(?i)(contact\s*(?:info|information|details)?|personal\s*(?:info|information|details)?)",
        "summary": r"(?i)(summary|profile|objective|about\s*me|professional\s*summary|career\s*objective)",
        "experience": r"(?i)(work\s*experience|professional\s*experience|experience|employment\s*history|work\s*history)",
        "education": r"(?i)(education|academic|qualifications|academic\s*background|educational\s*background)",
        "skills": r"(?i)(skills|technical\s*skills|core\s*competencies|competencies|technologies|tech\s*stack|proficiencies)",
        "projects": r"(?i)(projects|personal\s*projects|key\s*projects|academic\s*projects|notable\s*projects)",
        "certifications": r"(?i)(certifications?|certificates?|licenses?|professional\s*certifications?)",
        "achievements": r"(?i)(achievements?|awards?|honors?|accomplishments?|recognition)",
        "publications": r"(?i)(publications?|papers?|research\s*papers?)",
        "languages": r"(?i)(languages?|language\s*proficiency)",
        "interests": r"(?i)(interests?|hobbies|extracurricular)",
    }

    lines = text.split("\n")
    sections = {}
    current_section = "header"
    current_content = []

    for line in lines:
        line_stripped = line.strip()
        if not line_stripped:
            current_content.append("")
            continue

        matched = False
        for section_name, pattern in section_patterns.items():
            if re.match(pattern, line_stripped):
                # Save previous section
                if current_content:
                    sections[current_section] = "\n".join(current_content).strip()
                current_section = section_name
                current_content = []
                matched = True
                break

        if not matched:
            current_content.append(line_stripped)

    # Save last section
    if current_content:
        sections[current_section] = "\n".join(current_content).strip()

    return sections


def clean_text(text):
    """Clean and normalize extracted resume text."""
    # Remove excessive whitespace
    text = re.sub(r"\s+", " ", text)
    # Remove special unicode characters
    text = re.sub(r"[^\x00-\x7F]+", " ", text)
    # Normalize whitespace
    text = text.strip()
    return text