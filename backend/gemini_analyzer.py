"""
Gemini AI Analyzer Module
Google Gemini AI integration for intelligent resume analysis and career advice.
Falls back gracefully if API key is not configured.
"""

import os
import json

# Try to load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

GEMINI_AVAILABLE = False
genai = None

try:
    import google.generativeai as google_genai
    api_key = os.getenv("GEMINI_API_KEY", "")
    if api_key and api_key != "your_api_key_here":
        google_genai.configure(api_key=api_key)
        genai = google_genai
        GEMINI_AVAILABLE = True
except (ImportError, Exception):
    pass


def is_available():
    """Check if Gemini AI is available."""
    return GEMINI_AVAILABLE


def analyze_resume_quality(resume_text):
    """
    AI-powered resume quality analysis using Gemini.
    Returns structured feedback on content, format, and impact.
    """
    if not GEMINI_AVAILABLE:
        return _fallback_resume_analysis(resume_text)

    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        prompt = f"""You are an expert career coach and resume reviewer. Analyze this resume and provide detailed feedback.

RESUME TEXT:
{resume_text[:3000]}

Provide your response in this exact JSON format (no markdown, just JSON):
{{
    "overall_rating": <number 1-10>,
    "summary": "<2-3 sentence overall assessment>",
    "strengths": ["<strength 1>", "<strength 2>", "<strength 3>"],
    "weaknesses": ["<weakness 1>", "<weakness 2>", "<weakness 3>"],
    "improvement_suggestions": [
        {{"area": "<area>", "suggestion": "<specific actionable suggestion>"}},
        {{"area": "<area>", "suggestion": "<specific actionable suggestion>"}},
        {{"area": "<area>", "suggestion": "<specific actionable suggestion>"}}
    ],
    "ats_tips": ["<tip 1>", "<tip 2>", "<tip 3>"],
    "impact_score": <number 1-10>
}}"""

        response = model.generate_content(prompt)
        text = response.text.strip()
        # Clean markdown code blocks if present
        text = text.replace("```json", "").replace("```", "").strip()
        return json.loads(text)
    except Exception as e:
        return _fallback_resume_analysis(resume_text)


def generate_career_advice(resume_text, skills, experience_level):
    """
    AI-powered personalized career guidance.
    """
    if not GEMINI_AVAILABLE:
        return _fallback_career_advice(skills, experience_level)

    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        prompt = f"""You are a senior career advisor. Based on this candidate's profile, provide personalized career guidance.

SKILLS: {', '.join(skills[:30])}
EXPERIENCE LEVEL: {experience_level}
RESUME EXCERPT: {resume_text[:2000]}

Provide response in this exact JSON format (no markdown):
{{
    "recommended_path": "<best career path>",
    "reasoning": "<why this path suits them>",
    "next_steps": ["<step 1>", "<step 2>", "<step 3>"],
    "skills_to_learn": ["<skill 1>", "<skill 2>", "<skill 3>"],
    "industry_trends": ["<trend 1>", "<trend 2>"],
    "salary_insight": "<expected salary range>",
    "timeline": "<estimated time to reach next level>"
}}"""

        response = model.generate_content(prompt)
        text = response.text.strip().replace("```json", "").replace("```", "").strip()
        return json.loads(text)
    except Exception:
        return _fallback_career_advice(skills, experience_level)


def get_improvement_suggestions(resume_text, target_role=None):
    """Get AI-powered resume improvement suggestions for a target role."""
    if not GEMINI_AVAILABLE:
        return _fallback_suggestions(target_role)

    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        role_text = f" targeting the role of {target_role}" if target_role else ""
        prompt = f"""You are a resume optimization expert. Provide 5 specific, actionable improvements for this resume{role_text}.

RESUME TEXT:
{resume_text[:3000]}

Respond in this exact JSON format (no markdown):
{{
    "suggestions": [
        {{"title": "<short title>", "detail": "<specific actionable improvement>", "impact": "high/medium/low"}},
        {{"title": "<short title>", "detail": "<specific actionable improvement>", "impact": "high/medium/low"}},
        {{"title": "<short title>", "detail": "<specific actionable improvement>", "impact": "high/medium/low"}},
        {{"title": "<short title>", "detail": "<specific actionable improvement>", "impact": "high/medium/low"}},
        {{"title": "<short title>", "detail": "<specific actionable improvement>", "impact": "high/medium/low"}}
    ]
}}"""

        response = model.generate_content(prompt)
        text = response.text.strip().replace("```json", "").replace("```", "").strip()
        return json.loads(text)
    except Exception:
        return _fallback_suggestions(target_role)


# ===================== FALLBACK FUNCTIONS =====================

def _fallback_resume_analysis(resume_text):
    """Provide basic analysis when Gemini is not available."""
    word_count = len(resume_text.split())
    has_metrics = len(__import__('re').findall(r'\b\d+[%+]?\b', resume_text)) >= 3

    return {
        "overall_rating": 6,
        "summary": "AI analysis requires a Gemini API key. Based on basic analysis, your resume has standard structure. Configure GEMINI_API_KEY in .env for detailed AI-powered feedback.",
        "strengths": [
            "Resume text was successfully extracted",
            f"Contains {word_count} words",
            "Has parseable content for ATS systems"
        ],
        "weaknesses": [
            "Enable Gemini AI for detailed weakness analysis",
            "Add quantified achievements if not present" if not has_metrics else "Good use of metrics",
            "Ensure all key sections are present"
        ],
        "improvement_suggestions": [
            {"area": "AI Analysis", "suggestion": "Set GEMINI_API_KEY in .env file for AI-powered insights"},
            {"area": "Content", "suggestion": "Use action verbs and quantify achievements"},
            {"area": "Format", "suggestion": "Ensure clear section headers and consistent formatting"}
        ],
        "ats_tips": [
            "Use standard section headers (Experience, Education, Skills)",
            "Include relevant keywords from target job descriptions",
            "Avoid tables, images, and complex formatting"
        ],
        "impact_score": 5,
        "is_fallback": True
    }


def _fallback_career_advice(skills, experience_level):
    """Provide basic career advice without Gemini."""
    skill_str = ", ".join(skills[:10]) if skills else "Not detected"
    return {
        "recommended_path": "Configure Gemini AI for personalized recommendations",
        "reasoning": f"Based on your {experience_level} level and skills ({skill_str}), AI-powered analysis can provide detailed guidance.",
        "next_steps": [
            "Set up GEMINI_API_KEY for personalized advice",
            "Review the Career Path tab for skill-based recommendations",
            "Focus on building projects that showcase your strongest skills"
        ],
        "skills_to_learn": ["Check the Skill Gap Analysis for details"],
        "industry_trends": ["AI/ML continues strong growth", "Cloud & DevOps skills in high demand"],
        "salary_insight": "Varies by role and location",
        "timeline": "Depends on learning pace",
        "is_fallback": True
    }


def _fallback_suggestions(target_role=None):
    """Provide basic suggestions without Gemini."""
    role_text = f" for {target_role}" if target_role else ""
    return {
        "suggestions": [
            {"title": "Enable AI Analysis", "detail": f"Configure GEMINI_API_KEY in .env for AI-powered suggestions{role_text}", "impact": "high"},
            {"title": "Quantify Achievements", "detail": "Add numbers and percentages to demonstrate impact (e.g., 'Improved accuracy by 25%')", "impact": "high"},
            {"title": "Use Action Verbs", "detail": "Start bullet points with strong verbs: Built, Designed, Deployed, Optimized", "impact": "medium"},
            {"title": "Tailor Keywords", "detail": "Match your resume keywords to the target job description", "impact": "high"},
            {"title": "Add Projects", "detail": "Include 3-5 relevant projects with tech stack and measurable outcomes", "impact": "medium"},
        ],
        "is_fallback": True
    }
