# -*- coding: utf-8 -*-
"""Unit tests for resume parser & NER extractor."""

import pytest
from backend.parser import detect_sections, clean_text
from backend.ner_extractor import (
    extract_contact_info,
    extract_education,
    extract_experience,
)

SAMPLE_RESUME = """
John Doe
john.doe@example.com | (555) 123-4567 | linkedin.com/in/johndoe | github.com/johndoe

Summary
Passionate Software Engineer with 4 years of experience building scalable Python software.

Work Experience
Senior Developer at TechCorp (2020 - Present)
- Developed REST APIs using FastAPI and Python
- Built Machine Learning pipelines with PyTorch and Docker

Education
Bachelor of Computer Science in Software Engineering, State University

Skills
Python, FastAPI, PyTorch, Docker, PostgreSQL, Kubernetes, Git
"""


def test_clean_text():
    raw = "  Hello   World!\n\n  "
    cleaned = clean_text(raw)
    assert cleaned == "Hello World!"


def test_detect_sections():
    sections = detect_sections(SAMPLE_RESUME)
    assert "summary" in sections or "experience" in sections or "skills" in sections
    assert "skills" in sections or "education" in sections


def test_extract_contact_info():
    contact = extract_contact_info(SAMPLE_RESUME)
    assert contact.get("email") == "john.doe@example.com"
    assert "555" in contact.get("phone", "")
    assert "johndoe" in contact.get("linkedin", "")
    assert "johndoe" in contact.get("github", "")


def test_extract_education():
    edu = extract_education(SAMPLE_RESUME)
    assert len(edu.get("degrees", [])) > 0
    degree_raw = edu["degrees"][0]["raw"].lower()
    assert "bachelor" in degree_raw or "computer science" in degree_raw


def test_extract_experience():
    exp = extract_experience(SAMPLE_RESUME)
    assert exp.get("years") >= 4
