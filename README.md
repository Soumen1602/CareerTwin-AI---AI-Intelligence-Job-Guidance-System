<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-1.45+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/Sentence--Transformers-3.0-orange?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/XGBoost-Ensemble-blue?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Gemini_AI-Flash-4285F4?style=for-the-badge&logo=google&logoColor=white"/>
  <img src="https://img.shields.io/badge/Plotly-5.0+-3F4F75?style=for-the-badge&logo=plotly&logoColor=white"/>
</p>

<h1 align="center">🧬 CareerTwinAI</h1>
<h3 align="center">AI-Powered Career Intelligence & Job Guidance System</h3>

<p align="center">
  <i>An end-to-end AI platform that analyzes resumes using NLP, transformer embeddings, and gradient boosting to deliver real-time job matching, ATS scoring, salary prediction, interview preparation, and personalized career guidance.</i>
</p>

---

## 🚀 Live Demo

```
streamlit run app.py
```

> **Local URL:** `http://localhost:8501`

---

## ✨ Key Features

| # | Feature | Tech Used | Description |
|---|---------|-----------|-------------|
| 1 | 🎯 **Semantic Job Matching** | Sentence-Transformers (`all-MiniLM-L6-v2`) | Multi-factor matching (50% semantic + 30% skill + 20% experience) across 93+ real-world roles |
| 2 | 📋 **ATS Compatibility Scoring** | Custom NLP Pipeline | 7-dimension ATS analysis with section detection, keyword density, and formatting checks |
| 3 | 💰 **Salary Prediction** | XGBoost + LightGBM Ensemble | Predicts salary range based on skills, experience, and industry with feature importance breakdown |
| 4 | ✏️ **Bullet Point Analyzer** | STAR Format Engine | Detects weak resume bullets, suggests quantified improvements with impact scoring |
| 5 | 🎤 **Interview Question Generator** | Skill-Matched Q&A | 80+ personalized questions with smart answers, matched to YOUR skills and target role |
| 6 | 🧭 **Career Path Recommendations** | Weighted Scoring | 20+ career paths with growth trajectories, salary data, and learning roadmaps |
| 7 | 📈 **Market Trends 2026** | Industry Data | Top 15 trending skills with demand index and YoY growth analysis |
| 8 | 🤖 **Gemini AI Analysis** | Google Gemini Flash | AI-powered resume quality review, career advice, and improvement suggestions |
| 9 | 🔐 **Authentication** | Session-based Auth | Login/signup with analysis history tracking — SaaS-grade user experience |

---

## 🏗️ System Architecture

```
CareerTwinAI/
│
├── app.py                          # Main Streamlit application (7-tab premium UI)
├── ui_components.py                # Reusable UI components (gauges, cards, tags)
├── create_embeddings.py            # Job embedding generator script
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variable template
├── .gitignore                      # Git ignore rules
│
├── .streamlit/
│   └── config.toml                 # Emerald/cyan dark theme configuration
│
├── backend/
│   ├── __init__.py                 # Package initialization
│   ├── parser.py                   # PDF/DOCX text extraction + section detection
│   ├── ner_extractor.py            # Named Entity Recognition (contact, education, exp)
│   ├── skill_extractor.py          # 300+ skill taxonomy with alias resolution
│   ├── embedding_engine.py         # Sentence-Transformer embeddings (all-MiniLM-L6-v2)
│   ├── similarity_engine.py        # Multi-factor weighted job matching engine
│   ├── jd_matcher.py               # Resume vs Job Description comparison
│   ├── resume_strength.py          # 6-dimension resume quality scoring
│   ├── scoring_engine.py           # 7-dimension ATS compatibility engine
│   ├── salary_predictor.py         # XGBoost + LightGBM salary prediction
│   ├── career_recommender.py       # Career path recommendations (20+ paths)
│   ├── learning_roadmap.py         # Dynamic learning roadmap generation
│   ├── interview_generator.py      # AI interview question generator with answers
│   ├── bullet_improver.py          # STAR format bullet point analyzer
│   ├── market_insights.py          # 2026 market trends and industry data
│   ├── gemini_analyzer.py          # Google Gemini AI integration
│   └── auth.py                     # Authentication & user session management
│
└── database/
    └── jobs.csv                    # 93 real-world job roles across 11 categories
```

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | Streamlit + Custom CSS | Premium glassmorphism UI with emerald/cyan theme |
| **NLP/Embeddings** | Sentence-Transformers (`all-MiniLM-L6-v2`) | 384-dim semantic embeddings for job matching |
| **ML Models** | XGBoost, LightGBM (Ensemble) | Salary prediction with feature importance |
| **AI/LLM** | Google Gemini Flash API | Resume quality analysis and career advice |
| **NER** | Regex + Pattern Matching | Contact, education, experience, certification extraction |
| **Data Processing** | Pandas, NumPy, scikit-learn | Data pipeline and similarity computation |
| **Document Parsing** | pdfplumber, python-docx | PDF and DOCX text extraction |
| **Visualization** | Plotly | Interactive radar charts, bar charts, gauges |
| **Auth** | SHA-256 + Session State | Secure login/signup with history tracking |

---

## 📊 Matching Algorithm

The job matching engine uses a **multi-factor weighted scoring** approach:

```
Final Score = 0.50 × Semantic Similarity + 0.30 × Skill Match + 0.20 × Experience Fit
```

| Component | Method | Weight |
|-----------|--------|--------|
| **Semantic Similarity** | Cosine similarity between resume and job embeddings | 50% |
| **Skill Match** | Overlap ratio between extracted skills and job requirements | 30% |
| **Experience Fit** | Gaussian fit between candidate years and job level | 20% |

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/Soumen1602/CareerTwin-AI---AI-Intelligence-Job-Guidance-System.git
cd CareerTwin-AI---AI-Intelligence-Job-Guidance-System
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Generate Job Embeddings
```bash
python create_embeddings.py
```

### 5. (Optional) Configure Gemini AI
```bash
copy .env.example .env
# Add your free API key from https://aistudio.google.com/
```

### 6. Run the Application
```bash
streamlit run app.py
```

> App will be available at `http://localhost:8501`

---

## 📦 Dependencies

```
streamlit>=1.45.0
pandas>=2.0.0
numpy>=1.24.0
scikit-learn>=1.3.0
sentence-transformers>=3.0.0
pdfplumber>=0.10.0
python-docx>=1.0.0
plotly>=5.18.0
google-generativeai>=0.8.0
python-dotenv>=1.0.0
```

---

## 🔑 Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `GEMINI_API_KEY` | Optional | Google Gemini API key for AI features. Free at [aistudio.google.com](https://aistudio.google.com/) |

> The app works fully without the API key — AI features gracefully fall back to offline mode.

---

## 🧪 How It Works

1. **Upload Resume** → PDF/DOCX parsed and text extracted
2. **Skill Extraction** → 300+ skill taxonomy with alias resolution identifies technical skills
3. **Profile Building** → NER extracts contact info, education, experience, certifications
4. **Job Matching** → Semantic embeddings + skill overlap + experience fit scored against 93 jobs
5. **ATS Scoring** → 7-dimension compatibility analysis against ATS standards
6. **Salary Prediction** → XGBoost ensemble predicts salary range with feature importance
7. **Bullet Analysis** → STAR format scoring with improvement suggestions
8. **Interview Prep** → Skill-matched questions with smart answers generated
9. **Career Guidance** → 20+ career paths with learning roadmaps

---

## 👨‍💻 Author

**Soumendra Kumar Sahoo**

[![GitHub](https://img.shields.io/badge/GitHub-Soumen1602-181717?style=flat-square&logo=github)](https://github.com/Soumen1602)

---

## 📄 License

This project is for educational and portfolio purposes.

---

<p align="center">
  <b>Built with ❤️ using Python, Streamlit, Sentence-Transformers, XGBoost, and Google Gemini AI</b>
</p>
