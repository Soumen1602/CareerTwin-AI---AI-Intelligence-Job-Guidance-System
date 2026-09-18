<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/FastAPI-0.110+-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-1.45+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/Sentence--Transformers-3.0-orange?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/XGBoost-Regressor-blue?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/SQLAlchemy-ORM-red?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Pytest-Suite-green?style=for-the-badge&logo=pytest&logoColor=white"/>
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
</p>

<h1 align="center">🧬 CareerTwinAI</h1>
<h3 align="center">Production-Grade AI Career Intelligence & Job Guidance Platform</h3>

<p align="center">
  <i>An enterprise-ready, decoupled full-stack AI platform that parses resumes, executes 384-dim Sentence-Transformer semantic job matching, runs ML gradient boosting salary predictions, evaluates 7-dimension ATS compliance, and delivers generative AI career coaching via FastAPI microservices and Streamlit UI clients.</i>
</p>

---

## 🚀 Quick Launch

### Option A: Local Development
```bash
# 1. Clone Repository
git clone https://github.com/Soumen1602/CareerTwin-AI---AI-Intelligence-Job-Guidance-System.git
cd CareerTwin-AI---AI-Intelligence-Job-Guidance-System

# 2. Virtual Environment Setup
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS/Linux

# 3. Install Dependencies
pip install -r requirements.txt

# 4. Generate Job Embeddings & Train Salary Model
python create_embeddings.py
python train_salary_model.py

# 5. Launch FastAPI Backend Service (Port 8000)
uvicorn backend.api.main:app --reload --port 8000

# 6. Launch Streamlit Frontend Client (Port 8501)
streamlit run app.py
```

### Option B: Docker Containers
```bash
docker-compose up --build
```
> **FastAPI Docs:** `http://localhost:8000/docs`  
> **Streamlit UI:** `http://localhost:8501`

---

## ✨ Key Platform Features

| # | Feature | Architectural Layer | Tech Stack | Description |
|---|---------|---------------------|------------|-------------|
| 1 | 🎯 **Semantic Job Matching** | Core NLP Engine | Sentence-Transformers (`all-MiniLM-L6-v2`) | Multi-factor weighted match (50% semantic + 30% skill + 20% experience fit) across 93+ roles |
| 2 | 💰 **ML Salary Prediction** | Trained ML Pipeline | XGBoost + LightGBM Regressors | Trained gradient boosting model predicting salary range with feature importance breakdown |
| 3 | 📋 **ATS Compatibility Engine** | Analytical Pipeline | Custom Rule Engine + Regex | 7-dimension ATS compatibility evaluation with section detection and keyword density |
| 4 | ✏️ **STAR Bullet Point Analyzer** | NLP & Rule Engine | Regex + STAR Heuristics | Identifies weak verbs, passive voice, missing metrics, and provides automated bullet rewrites |
| 5 | 🎤 **Interview Question Generator** | Q&A Engine | Skill-Matched Question Bank | Personalized technical, behavioral, and situational questions paired with structured smart answers |
| 6 | 🤖 **Gemini AI Coaching** | External LLM API | Google Gemini 2.0 Flash | AI qualitative resume review, strengths/weaknesses breakdown, and career guidance |
| 7 | 🗄️ **Relational Persistence** | Database & ORM | SQLite + SQLAlchemy | User authentication (bcrypt salted passwords) and analysis history tracking |
| 8 | ⚡ **REST API Microservice** | API Layer | FastAPI + Pydantic | OpenAPI-documented REST endpoints (`/api/v1/parse`, `/api/v1/match`, `/api/v1/ats`) |
| 9 | 🧪 **Automated Testing** | Quality Assurance | Pytest + HTTPX | Comprehensive unit and API integration test suite |

---

## 🏗️ System Architecture

```
CareerTwinAI/
│
├── app.py                          # Streamlit Frontend Application Client
├── ui_components.py                # Reusable UI Glassmorphism & Metric Components
├── create_embeddings.py            # Precomputes 384-dim job role vector embeddings
├── train_salary_model.py           # Trains & serializes real XGBoost salary regressor
├── requirements.txt                # Enterprise Python Dependencies
├── Dockerfile.backend              # Docker build file for FastAPI service
├── Dockerfile.frontend             # Docker build file for Streamlit frontend
├── docker-compose.yml              # Multi-container orchestration specification
├── .env.example                    # Environment variable configuration template
├── .gitignore                      # Workspace Git Exclusion Rules
│
├── .streamlit/
│   └── config.toml                 # Dark Emerald/Cyan UI Theme Configuration
│
├── backend/
│   ├── api/                        # Decoupled REST API (FastAPI)
│   │   ├── main.py                 # FastAPI application entrypoint & middleware
│   │   ├── schemas.py              # Pydantic request/response validation schemas
│   │   └── routers/                # Endpoint controllers (/match, /ats, /salary, /auth)
│   │
│   ├── database/                   # Database & ORM Layer
│   │   ├── session.py              # SQLAlchemy database engine connection
│   │   └── models.py               # ORM Database Models (User, AnalysisHistory)
│   │
│   ├── parser.py                   # PDF/DOCX text extraction & section parser
│   ├── ner_extractor.py            # Regex Named Entity Recognition (contact, exp, degree)
│   ├── skill_extractor.py          # 300+ skill taxonomy & alias resolution engine
│   ├── embedding_engine.py         # Sentence-Transformer (all-MiniLM-L6-v2) vectorizer
│   ├── similarity_engine.py        # Multi-factor job matching scoring algorithm
│   ├── jd_matcher.py               # Resume vs Custom Job Description matcher
│   ├── resume_strength.py          # 6-dimension quality grade calculator
│   ├── scoring_engine.py           # 7-dimension ATS compatibility engine
│   ├── salary_predictor.py         # Trained XGBoost model inference module
│   ├── career_recommender.py       # Weighted career path trajectory recommender
│   ├── learning_roadmap.py         # Skill-gap learning roadmap generator
│   ├── interview_generator.py      # Personalized Q&A generator with smart answers
│   ├── bullet_improver.py          # STAR format bullet analyzer & rewrite engine
│   ├── market_insights.py          # 2026 market trends data
│   ├── gemini_analyzer.py          # Google Gemini 2.0 Flash integration & fallbacks
│   └── auth.py                     # Bcrypt salted password & user session handling
│
├── tests/                          # Automated Testing Suite (Pytest)
│   ├── test_parser.py              # Unit tests for text parsing & section detection
│   ├── test_similarity.py          # Unit tests for embedding vector match calculation
│   ├── test_salary.py              # Unit tests for XGBoost salary model inference
│   └── test_api.py                 # Integration tests for FastAPI endpoints
│
└── database/
    ├── jobs.csv                    # Dataset of 93 real-world job roles across 11 categories
    ├── jobs_with_embeddings.pkl    # Precomputed job embedding matrix
    └── salary_model.pkl            # Trained XGBoost regressor model pickle
```

---

## 🛠️ Tech Stack Matrix

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend Client** | Streamlit + Custom CSS + Plotly | Glassmorphism dashboard UI rendering charts and analytics |
| **Backend Service** | FastAPI + Uvicorn + Pydantic | Asynchronous REST API microservice with request validation |
| **Database & Security** | SQLAlchemy + SQLite + Bcrypt | Relational persistence and salted password authentication |
| **NLP & Vectors** | Sentence-Transformers (`all-MiniLM-L6-v2`) | 384-dimensional dense semantic text embeddings |
| **Machine Learning** | XGBoost + LightGBM + scikit-learn | Trained gradient boosting model for salary inference |
| **Generative AI** | Google Gemini 2.0 Flash API | LLM resume quality review and career advice |
| **Document Parsing** | pdfplumber + python-docx | Text extraction from PDF and DOCX files |
| **Quality Assurance** | Pytest + HTTPX | Automated unit testing and REST API integration tests |
| **DevOps** | Docker + Docker Compose | Containerization and multi-service deployment |

---

## 📊 Matching Algorithm Formula

```
Final Match Score = 0.50 × Semantic Similarity + 0.30 × Skill Overlap + 0.20 × Experience Fit
```

| Component | Method | Weight |
|-----------|--------|--------|
| **Semantic Similarity** | Cosine similarity between 384-dim resume & job embeddings | 50% |
| **Skill Match** | Overlap ratio between extracted resume skills & job requirements | 30% |
| **Experience Fit** | Scaled ratio of candidate experience years to job level | 20% |

---

## 🧪 Testing & Verification

Run the automated test suite with Pytest:
```bash
pytest tests/ -v
```

---

## 👨‍💻 Author

**Soumendra Kumar Sahoo**  
[![GitHub](https://img.shields.io/badge/GitHub-Soumen1602-181717?style=flat-square&logo=github)](https://github.com/Soumen1602)

---

## 📄 License

Educational and portfolio release under MIT License.
