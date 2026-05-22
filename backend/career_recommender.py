"""
Career Recommender Module
Recommends career paths based on skills, experience, and industry trends.
"""

CAREER_PATHS = {
    "Data Scientist": {
        "skills": ["python","machine learning","statistics","pandas","numpy","sql","data visualization","deep learning","scikit-learn","tensorflow"],
        "description": "Build predictive models and extract insights from data",
        "growth": "High",
        "avg_salary": "$120K",
    },
    "Machine Learning Engineer": {
        "skills": ["python","tensorflow","pytorch","mlops","docker","kubernetes","machine learning","deep learning","ci/cd","aws"],
        "description": "Deploy and scale ML models in production",
        "growth": "Very High",
        "avg_salary": "$140K",
    },
    "Data Analyst": {
        "skills": ["sql","python","excel","power bi","tableau","statistics","data visualization","pandas","reporting","google analytics"],
        "description": "Analyze business data and create actionable insights",
        "growth": "High",
        "avg_salary": "$80K",
    },
    "AI Engineer": {
        "skills": ["python","deep learning","nlp","computer vision","tensorflow","pytorch","transformers","langchain","openai","vector databases"],
        "description": "Build AI-powered applications and systems",
        "growth": "Very High",
        "avg_salary": "$150K",
    },
    "Data Engineer": {
        "skills": ["python","sql","spark","airflow","aws","kafka","etl","docker","data warehousing","terraform"],
        "description": "Design and build data pipelines and infrastructure",
        "growth": "Very High",
        "avg_salary": "$130K",
    },
    "NLP Engineer": {
        "skills": ["python","nlp","transformers","hugging face","spacy","bert","pytorch","text classification","sentiment analysis","deep learning"],
        "description": "Develop NLP solutions for text understanding",
        "growth": "Very High",
        "avg_salary": "$135K",
    },
    "Computer Vision Engineer": {
        "skills": ["python","computer vision","opencv","pytorch","tensorflow","image processing","object detection","deep learning","cuda","segmentation"],
        "description": "Build vision systems for image and video analysis",
        "growth": "High",
        "avg_salary": "$130K",
    },
    "MLOps Engineer": {
        "skills": ["python","docker","kubernetes","mlflow","aws","terraform","ci/cd","airflow","monitoring","linux"],
        "description": "Build ML infrastructure and deployment pipelines",
        "growth": "Very High",
        "avg_salary": "$135K",
    },
    "Backend Developer": {
        "skills": ["python","django","flask","fastapi","sql","postgresql","redis","docker","rest api","git"],
        "description": "Build server-side applications and APIs",
        "growth": "High",
        "avg_salary": "$110K",
    },
    "Full Stack Developer": {
        "skills": ["python","javascript","react","django","sql","html","css","docker","rest api","node.js"],
        "description": "Develop end-to-end web applications",
        "growth": "High",
        "avg_salary": "$115K",
    },
    "DevOps Engineer": {
        "skills": ["docker","kubernetes","aws","terraform","ci/cd","jenkins","linux","ansible","monitoring","python"],
        "description": "Build CI/CD pipelines and cloud infrastructure",
        "growth": "High",
        "avg_salary": "$125K",
    },
    "Cloud Architect": {
        "skills": ["aws","azure","gcp","terraform","docker","kubernetes","system design","security","networking","cost optimization"],
        "description": "Design enterprise cloud solutions",
        "growth": "High",
        "avg_salary": "$160K",
    },
    "Generative AI Engineer": {
        "skills": ["python","langchain","openai","vector databases","rag","prompt engineering","transformers","pytorch","fine-tuning","llm"],
        "description": "Build generative AI solutions with LLMs",
        "growth": "Explosive",
        "avg_salary": "$155K",
    },
    "Research Scientist": {
        "skills": ["python","deep learning","pytorch","mathematics","research","publications","statistics","tensorflow","experimentation","optimization"],
        "description": "Conduct AI/ML research and publish findings",
        "growth": "High",
        "avg_salary": "$145K",
    },
    "Business Intelligence Analyst": {
        "skills": ["sql","power bi","tableau","python","etl","data warehousing","dax","data modeling","reporting","stakeholder management"],
        "description": "Design BI dashboards and reporting systems",
        "growth": "Moderate",
        "avg_salary": "$90K",
    },
    "Cybersecurity Analyst": {
        "skills": ["network security","python","linux","penetration testing","siem","vulnerability assessment","incident response","compliance","firewalls","risk assessment"],
        "description": "Protect systems from security threats",
        "growth": "Very High",
        "avg_salary": "$100K",
    },
    "Quantitative Analyst": {
        "skills": ["python","r","statistics","mathematics","machine learning","time series","financial modeling","sql","c++","stochastic calculus"],
        "description": "Develop quantitative models for finance",
        "growth": "High",
        "avg_salary": "$150K",
    },
    "Product Manager (Technical)": {
        "skills": ["product strategy","agile","sql","data analysis","user research","stakeholder management","roadmap planning","a/b testing","metrics","jira"],
        "description": "Drive product vision and coordinate teams",
        "growth": "High",
        "avg_salary": "$130K",
    },
    "Analytics Engineer": {
        "skills": ["sql","dbt","python","snowflake","airflow","data modeling","git","analytics","testing","documentation"],
        "description": "Bridge data engineering and analytics",
        "growth": "Very High",
        "avg_salary": "$120K",
    },
    "Robotics Engineer": {
        "skills": ["python","ros","c++","computer vision","control systems","deep learning","sensor fusion","embedded systems","linux","matlab"],
        "description": "Design and program robotic systems",
        "growth": "High",
        "avg_salary": "$120K",
    },
}


def recommend_careers(skills, experience_years=0, top_n=5):
    """
    Recommend career paths based on extracted skills and experience.
    Returns sorted list of career recommendations with scores and details.
    """
    skills_lower = set(s.lower().strip() for s in skills)
    recommendations = []

    for career, info in CAREER_PATHS.items():
        career_skills = set(s.lower() for s in info["skills"])
        matched = skills_lower & career_skills
        missing = career_skills - skills_lower

        score = len(matched) / len(career_skills) if career_skills else 0

        recommendations.append({
            "career": career,
            "score": round(score * 100, 1),
            "matched_skills": sorted(list(matched)),
            "missing_skills": sorted(list(missing)),
            "matched_count": len(matched),
            "total_required": len(career_skills),
            "description": info["description"],
            "growth": info["growth"],
            "avg_salary": info["avg_salary"],
        })

    recommendations.sort(key=lambda x: x["score"], reverse=True)
    return recommendations[:top_n]


def get_growth_trajectory(current_role, experience_years):
    """Suggest career growth trajectory based on current level."""
    trajectories = {
        "Data Analyst": ["Senior Data Analyst","Data Scientist","Lead Data Scientist","Data Science Manager"],
        "Data Scientist": ["Senior Data Scientist","Lead Data Scientist","Data Science Manager","VP of Data"],
        "ML Engineer": ["Senior ML Engineer","Staff ML Engineer","ML Architect","VP of Engineering"],
        "Data Engineer": ["Senior Data Engineer","Staff Data Engineer","Data Architect","VP of Data Engineering"],
        "Backend Developer": ["Senior Backend Developer","Staff Engineer","Engineering Manager","CTO"],
        "DevOps Engineer": ["Senior DevOps Engineer","Platform Architect","VP of Infrastructure","CTO"],
    }

    for role, path in trajectories.items():
        if role.lower() in current_role.lower():
            if experience_years < 3:
                return path[:2]
            elif experience_years < 7:
                return path[1:3]
            else:
                return path[2:]

    return ["Senior Role", "Lead/Staff Role", "Director/VP"]