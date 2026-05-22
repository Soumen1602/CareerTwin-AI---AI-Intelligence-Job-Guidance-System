"""
Learning Roadmap Module
Dynamic learning roadmap generation based on skill gaps with resources and timelines.
"""


SKILL_RESOURCES = {
    "python": {"course": "Python for Data Science (Coursera)", "time": "4 weeks", "level": "Beginner"},
    "machine learning": {"course": "Machine Learning Specialization - Andrew Ng", "time": "8 weeks", "level": "Intermediate"},
    "deep learning": {"course": "Deep Learning Specialization - Andrew Ng", "time": "10 weeks", "level": "Advanced"},
    "tensorflow": {"course": "TensorFlow Developer Certificate", "time": "6 weeks", "level": "Intermediate"},
    "pytorch": {"course": "PyTorch for Deep Learning (Udacity)", "time": "6 weeks", "level": "Intermediate"},
    "sql": {"course": "SQL for Data Science (Coursera)", "time": "3 weeks", "level": "Beginner"},
    "aws": {"course": "AWS Solutions Architect Associate", "time": "8 weeks", "level": "Intermediate"},
    "docker": {"course": "Docker & Kubernetes Bootcamp", "time": "4 weeks", "level": "Intermediate"},
    "kubernetes": {"course": "Certified Kubernetes Administrator (CKA)", "time": "8 weeks", "level": "Advanced"},
    "spark": {"course": "Apache Spark with Python (Databricks)", "time": "6 weeks", "level": "Intermediate"},
    "nlp": {"course": "NLP Specialization (Coursera)", "time": "8 weeks", "level": "Advanced"},
    "computer vision": {"course": "CS231n: CNN for Visual Recognition", "time": "10 weeks", "level": "Advanced"},
    "statistics": {"course": "Statistics with Python (Coursera)", "time": "6 weeks", "level": "Beginner"},
    "pandas": {"course": "Data Analysis with Pandas (DataCamp)", "time": "3 weeks", "level": "Beginner"},
    "data visualization": {"course": "Data Visualization with Python (Coursera)", "time": "4 weeks", "level": "Beginner"},
    "tableau": {"course": "Tableau Desktop Specialist", "time": "4 weeks", "level": "Beginner"},
    "power bi": {"course": "Microsoft Power BI Data Analyst", "time": "6 weeks", "level": "Intermediate"},
    "git": {"course": "Git & GitHub Crash Course", "time": "1 week", "level": "Beginner"},
    "linux": {"course": "Linux Command Line Basics", "time": "2 weeks", "level": "Beginner"},
    "ci/cd": {"course": "CI/CD with GitHub Actions", "time": "3 weeks", "level": "Intermediate"},
    "terraform": {"course": "HashiCorp Terraform Associate", "time": "6 weeks", "level": "Intermediate"},
    "airflow": {"course": "Apache Airflow Fundamentals", "time": "4 weeks", "level": "Intermediate"},
    "mlops": {"course": "MLOps Specialization (Coursera)", "time": "8 weeks", "level": "Advanced"},
    "react": {"course": "React - The Complete Guide (Udemy)", "time": "6 weeks", "level": "Intermediate"},
    "javascript": {"course": "JavaScript: The Complete Guide", "time": "6 weeks", "level": "Beginner"},
    "django": {"course": "Django for Everybody (Coursera)", "time": "6 weeks", "level": "Intermediate"},
    "fastapi": {"course": "FastAPI Complete Course", "time": "3 weeks", "level": "Intermediate"},
    "langchain": {"course": "LangChain for LLM Apps (DeepLearning.AI)", "time": "4 weeks", "level": "Intermediate"},
    "transformers": {"course": "Hugging Face NLP Course", "time": "6 weeks", "level": "Advanced"},
    "prompt engineering": {"course": "ChatGPT Prompt Engineering (DeepLearning.AI)", "time": "2 weeks", "level": "Beginner"},
    "azure": {"course": "Azure Fundamentals AZ-900", "time": "4 weeks", "level": "Beginner"},
    "gcp": {"course": "Google Cloud Associate Engineer", "time": "8 weeks", "level": "Intermediate"},
    "mongodb": {"course": "MongoDB University Courses", "time": "4 weeks", "level": "Intermediate"},
    "redis": {"course": "Redis University - RU101", "time": "2 weeks", "level": "Intermediate"},
    "kafka": {"course": "Apache Kafka for Beginners", "time": "4 weeks", "level": "Intermediate"},
    "scikit-learn": {"course": "Scikit-Learn Tutorial (Official Docs)", "time": "3 weeks", "level": "Beginner"},
    "numpy": {"course": "NumPy for Data Science", "time": "2 weeks", "level": "Beginner"},
    "opencv": {"course": "OpenCV Python Course (freeCodeCamp)", "time": "4 weeks", "level": "Intermediate"},
    "rag": {"course": "Building RAG Applications (LlamaIndex)", "time": "4 weeks", "level": "Advanced"},
    "vector databases": {"course": "Vector Databases: From Embeddings to Apps", "time": "3 weeks", "level": "Intermediate"},
    "fine-tuning": {"course": "Fine-tuning LLMs (DeepLearning.AI)", "time": "4 weeks", "level": "Advanced"},
}


def generate_learning_roadmap(missing_skills, target_role=None):
    """
    Generate a structured learning roadmap based on missing skills.
    Categorizes into Immediate, Short-term, and Long-term goals.
    """
    roadmap = {"immediate": [], "short_term": [], "long_term": []}

    for i, skill in enumerate(missing_skills):
        skill_lower = skill.lower().strip()
        resource = SKILL_RESOURCES.get(skill_lower, {
            "course": f"Learn {skill} — Search on Coursera/Udemy",
            "time": "4 weeks",
            "level": "Intermediate"
        })

        item = {
            "skill": skill,
            "course": resource["course"],
            "estimated_time": resource["time"],
            "level": resource["level"],
            "priority": _get_priority(i, len(missing_skills)),
        }

        if i < 3:
            roadmap["immediate"].append(item)
        elif i < 7:
            roadmap["short_term"].append(item)
        else:
            roadmap["long_term"].append(item)

    return roadmap


def _get_priority(index, total):
    """Assign priority based on position in missing skills list."""
    if index < 3:
        return "🔴 Critical"
    elif index < 7:
        return "🟡 Important"
    else:
        return "🟢 Nice to Have"


def estimate_total_learning_time(roadmap):
    """Estimate total learning time from a roadmap."""
    total_weeks = 0
    for phase in ["immediate", "short_term", "long_term"]:
        for item in roadmap[phase]:
            time_str = item["estimated_time"]
            try:
                weeks = int(time_str.split()[0])
                total_weeks += weeks
            except (ValueError, IndexError):
                total_weeks += 4
    return total_weeks