"""
Market Insights Module
Provides trending skills analysis and industry demand data.
"""

TRENDING_SKILLS_2026 = [
    {"skill": "Generative AI / LLMs", "demand": 98, "growth": "+340%", "category": "AI"},
    {"skill": "Prompt Engineering", "demand": 94, "growth": "+280%", "category": "AI"},
    {"skill": "LangChain / RAG", "demand": 91, "growth": "+250%", "category": "AI"},
    {"skill": "MLOps / Model Deployment", "demand": 88, "growth": "+120%", "category": "ML"},
    {"skill": "Kubernetes / Docker", "demand": 86, "growth": "+65%", "category": "DevOps"},
    {"skill": "PyTorch", "demand": 85, "growth": "+45%", "category": "ML"},
    {"skill": "Computer Vision (YOLO, etc.)", "demand": 82, "growth": "+55%", "category": "AI"},
    {"skill": "Apache Spark / Big Data", "demand": 80, "growth": "+30%", "category": "Data"},
    {"skill": "Cloud (AWS/GCP/Azure)", "demand": 79, "growth": "+35%", "category": "Cloud"},
    {"skill": "Terraform / IaC", "demand": 76, "growth": "+50%", "category": "DevOps"},
    {"skill": "Vector Databases", "demand": 74, "growth": "+200%", "category": "AI"},
    {"skill": "dbt / Analytics Engineering", "demand": 72, "growth": "+90%", "category": "Data"},
    {"skill": "FastAPI / Microservices", "demand": 70, "growth": "+60%", "category": "Dev"},
    {"skill": "TensorFlow / Keras", "demand": 68, "growth": "+20%", "category": "ML"},
    {"skill": "Cybersecurity / Zero Trust", "demand": 65, "growth": "+40%", "category": "Security"},
]

INDUSTRY_INSIGHTS = [
    {"title": "AI/ML Engineer roles grew 3x in 2025-2026", "icon": "📈"},
    {"title": "75% of Fortune 500 now require GenAI skills", "icon": "🏢"},
    {"title": "MLOps is the #1 skill gap in data teams", "icon": "⚠️"},
    {"title": "Remote data science roles increased 45% YoY", "icon": "🌍"},
    {"title": "Average DS salary: $125K (up 12% from 2024)", "icon": "💰"},
]


def get_trending_skills():
    return TRENDING_SKILLS_2026

def get_industry_insights():
    return INDUSTRY_INSIGHTS

def get_skill_demand_match(user_skills):
    """Check which trending skills the user has."""
    user_lower = set(s.lower() for s in user_skills)
    has = []
    missing = []
    for item in TRENDING_SKILLS_2026:
        skill_words = item["skill"].lower().split("/")[0].strip().split("(")[0].strip()
        found = any(w in " ".join(user_lower) for w in skill_words.split() if len(w) > 3)
        if found:
            has.append(item)
        else:
            missing.append(item)
    return has, missing
