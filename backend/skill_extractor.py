"""
Skill Extractor Module — High-Precision Edition
Extracts skills from resume text using a curated taxonomy.
Designed for accuracy over recall — avoids false positives.
"""

import re

# ============================================================
# MASTER SKILL TAXONOMY — Curated for precision matching
# Only includes skills with 3+ character length to avoid false matches
# ============================================================
SKILL_TAXONOMY = {
    "Programming Languages": [
        "python", "java", "javascript", "typescript", "c++", "c#",
        "r programming", "scala", "golang", "rust", "ruby", "php", "swift",
        "kotlin", "matlab", "julia", "perl", "bash", "shell scripting",
        "dart", "solidity", "sql", "plsql", "nosql", "graphql",
    ],
    "Machine Learning & AI": [
        "machine learning", "deep learning", "neural networks",
        "reinforcement learning", "supervised learning", "unsupervised learning",
        "transfer learning", "random forest", "gradient boosting",
        "xgboost", "lightgbm", "catboost", "support vector machine",
        "decision trees", "logistic regression", "linear regression",
        "naive bayes", "k-means", "clustering",
        "feature engineering", "feature selection", "hyperparameter tuning",
        "cross-validation", "model deployment", "model optimization",
        "generative ai", "large language models", "prompt engineering",
        "fine-tuning", "retrieval augmented generation",
    ],
    "Deep Learning Frameworks": [
        "tensorflow", "pytorch", "keras", "jax",
        "onnx", "tensorrt", "tflite",
        "hugging face", "transformers", "langchain", "llamaindex",
        "openai api", "stable diffusion", "sentence-transformers",
    ],
    "NLP": [
        "natural language processing", "text mining",
        "text classification", "sentiment analysis", "named entity recognition",
        "tokenization", "word embeddings", "word2vec",
        "bert", "gpt", "roberta",
        "attention mechanism", "language modeling",
        "machine translation", "text generation", "summarization",
        "question answering", "information extraction",
        "topic modeling", "spacy", "nltk", "gensim",
    ],
    "Computer Vision": [
        "computer vision", "image processing", "object detection",
        "image classification", "image segmentation", "semantic segmentation",
        "pose estimation", "face recognition",
        "optical character recognition", "yolo",
        "generative adversarial networks", "diffusion models",
        "video analysis", "opencv",
    ],
    "Data Science & Analytics": [
        "data science", "data analysis", "data analytics",
        "exploratory data analysis", "data visualization",
        "statistical analysis", "hypothesis testing", "a/b testing",
        "bayesian statistics", "regression analysis",
        "time series analysis", "forecasting", "anomaly detection",
        "customer segmentation", "churn prediction", "recommendation systems",
        "collaborative filtering", "cohort analysis", "funnel analysis",
        "causal inference",
    ],
    "Data Libraries & Tools": [
        "pandas", "numpy", "scipy", "matplotlib", "seaborn",
        "plotly", "bokeh", "altair", "d3.js",
        "scikit-learn", "statsmodels", "prophet",
        "dask", "polars", "jupyter notebook", "google colab",
    ],
    "Big Data & Data Engineering": [
        "apache spark", "pyspark", "hadoop", "apache hive",
        "apache kafka", "apache flink", "apache airflow",
        "etl pipelines", "data pipeline", "data lake",
        "data warehouse", "data modeling", "data governance",
        "data quality", "dbt", "great expectations",
        "delta lake", "data mesh",
    ],
    "Databases": [
        "mysql", "postgresql", "sqlite", "oracle database",
        "sql server", "mariadb", "mongodb", "cassandra",
        "redis", "elasticsearch", "neo4j", "dynamodb",
        "influxdb", "clickhouse", "snowflake", "bigquery",
        "redshift", "databricks", "pinecone", "weaviate",
        "milvus", "chromadb", "faiss",
    ],
    "Cloud Platforms": [
        "amazon web services", "microsoft azure",
        "google cloud platform",
        "aws ec2", "aws s3", "aws lambda", "aws sagemaker",
        "aws glue", "azure machine learning",
        "vertex ai", "cloud run",
    ],
    "DevOps & Infrastructure": [
        "docker", "kubernetes", "helm",
        "terraform", "ansible",
        "jenkins", "github actions", "gitlab ci",
        "ci/cd pipelines", "continuous integration",
        "infrastructure as code",
        "prometheus", "grafana", "datadog",
        "elk stack", "microservices", "serverless",
    ],
    "MLOps": [
        "mlops", "mlflow", "kubeflow", "weights and biases",
        "dvc", "model monitoring", "feature store",
        "model serving", "bentoml",
        "distributed training", "experiment tracking",
    ],
    "Web Development": [
        "html", "css", "react", "angular", "vue.js", "next.js",
        "node.js", "express.js", "django", "flask", "fastapi",
        "spring boot", "rest api", "graphql api", "grpc",
        "websocket", "tailwind css", "bootstrap",
        "redux", "responsive design",
    ],
    "BI & Visualization": [
        "tableau", "power bi", "looker",
        "google analytics", "metabase",
        "amplitude", "mixpanel",
    ],
    "Version Control & Tools": [
        "git", "github", "gitlab", "bitbucket",
        "jira", "confluence",
        "agile methodology", "scrum",
        "linux", "vim", "vs code",
    ],
    "Soft Skills": [
        "leadership", "communication skills", "teamwork",
        "problem solving", "critical thinking",
        "project management", "stakeholder management",
        "mentoring", "strategic thinking",
        "technical writing", "research",
    ],
}

# Precise aliases — only confident mappings
SKILL_ALIASES = {
    "ml": "machine learning",
    "dl": "deep learning",
    "nlp": "natural language processing",
    "cv": "computer vision",
    "k8s": "kubernetes",
    "aws": "amazon web services",
    "gcp": "google cloud platform",
    "azure": "microsoft azure",
    "sklearn": "scikit-learn",
    "sk-learn": "scikit-learn",
    "postgres": "postgresql",
    "mongo": "mongodb",
    "es": "elasticsearch",
    "tf": "tensorflow",
    "js": "javascript",
    "ts": "typescript",
    "rl": "reinforcement learning",
    "cnn": "neural networks",
    "rnn": "neural networks",
    "lstm": "neural networks",
    "llm": "large language models",
    "rag": "retrieval augmented generation",
    "svm": "support vector machine",
    "pca": "dimensionality reduction",
    "knn": "k-nearest neighbors",
    "spark": "apache spark",
    "kafka": "apache kafka",
    "airflow": "apache airflow",
    "hive": "apache hive",
    "flink": "apache flink",
    "power_bi": "power bi",
    "powerbi": "power bi",
}


def get_all_skills_flat():
    """Get a flat list of all skills from the taxonomy."""
    all_skills = []
    for category_skills in SKILL_TAXONOMY.values():
        all_skills.extend(category_skills)
    return list(set(all_skills))


def extract_skills_from_text(text, master_skill_list=None):
    """
    Extract skills from text with high precision.
    Only returns skills that are genuinely present in the text.
    """
    if master_skill_list is None:
        master_skill_list = get_all_skills_flat()

    text_lower = text.lower()
    found_skills = set()

    for skill in master_skill_list:
        skill_clean = skill.strip().lower()
        if not skill_clean or len(skill_clean) < 2:
            continue
        escaped = re.escape(skill_clean)
        try:
            if re.search(rf"\b{escaped}\b", text_lower):
                found_skills.add(skill_clean)
        except re.error:
            if skill_clean in text_lower:
                found_skills.add(skill_clean)

    # Check aliases — but only add the canonical name, and only for standalone matches
    for alias, canonical in SKILL_ALIASES.items():
        alias_lower = alias.lower()
        # Skip very short aliases (2 chars or less) unless they have word boundaries
        if len(alias_lower) <= 2:
            # For 2-char aliases, require them to be standalone (surrounded by spaces/punctuation)
            if re.search(rf"(?<![a-zA-Z]){re.escape(alias_lower)}(?![a-zA-Z])", text_lower):
                found_skills.add(canonical)
        else:
            escaped_alias = re.escape(alias_lower)
            try:
                if re.search(rf"\b{escaped_alias}\b", text_lower):
                    found_skills.add(canonical)
            except re.error:
                pass

    # Remove any entries that are substrings of other entries (dedup)
    # e.g., if we have both "machine learning" and "deep learning", keep both
    # but if we have "sql" and "mysql", keep both since they're different
    return sorted(list(found_skills))


def categorize_skills(skills):
    """Categorize a list of skills into their taxonomy categories."""
    categorized = {}
    for category, category_skills in SKILL_TAXONOMY.items():
        category_lower = [cs.lower() for cs in category_skills]
        matched = [s for s in skills if s.lower() in category_lower]
        if matched:
            categorized[category] = matched
    return categorized


def get_skill_match_score(resume_skills, job_skills):
    """Calculate skill match score between resume and job requirements."""
    resume_set = set(s.lower().strip() for s in resume_skills)
    job_set = set(s.lower().strip() for s in job_skills)

    if not job_set:
        return 1.0, [], list(resume_set)

    matched = resume_set & job_set
    missing = job_set - resume_set
    extra = resume_set - job_set

    score = len(matched) / len(job_set) if job_set else 0
    return score, sorted(list(missing)), sorted(list(extra))