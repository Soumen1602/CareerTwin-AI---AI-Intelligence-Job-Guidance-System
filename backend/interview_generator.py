"""Interview Question Generator — with compact smart answers"""
import re, random

QUESTIONS = [
    # TECHNICAL - General
    {"q":"Walk me through your most challenging project and the technical decisions you made.","a":"I led [project] where I chose [tech] over alternatives because of [reason]. Key challenge was [X], solved by [approach], resulting in [metric].","cat":"technical","diff":"medium","tags":["general"]},
    {"q":"How do you approach debugging a complex production issue?","a":"I follow: 1) Reproduce → 2) Isolate with logs/metrics → 3) Hypothesize → 4) Binary search the root cause → 5) Fix + add monitoring to prevent recurrence.","cat":"technical","diff":"medium","tags":["general"]},
    {"q":"Explain the difference between SQL and NoSQL databases. When would you use each?","a":"SQL for structured, relational data with ACID guarantees (e.g., financial records). NoSQL for flexible schemas, high write throughput, or hierarchical data (e.g., user profiles, real-time feeds).","cat":"technical","diff":"easy","tags":["sql","databases","nosql"]},
    # TECHNICAL - Python/ML
    {"q":"What are Python decorators and give a practical use case?","a":"Functions that wrap other functions to extend behavior without modifying them. Use cases: @cache for memoization, @login_required for auth, @retry for fault tolerance.","cat":"technical","diff":"medium","tags":["python"]},
    {"q":"Explain the bias-variance tradeoff in machine learning.","a":"High bias = underfitting (too simple). High variance = overfitting (too complex). Goal: find the sweet spot via cross-validation, regularization, or ensemble methods.","cat":"technical","diff":"medium","tags":["machine learning","data science"]},
    {"q":"How would you handle class imbalance in a classification problem?","a":"Techniques: SMOTE/oversampling, class weights, stratified splits, focal loss, anomaly detection approach. Choice depends on severity — I'd start with class weights + stratified CV.","cat":"technical","diff":"medium","tags":["machine learning","data science"]},
    {"q":"What is the difference between L1 and L2 regularization?","a":"L1 (Lasso) drives coefficients to zero → feature selection. L2 (Ridge) shrinks coefficients → handles multicollinearity. ElasticNet combines both.","cat":"technical","diff":"medium","tags":["machine learning"]},
    {"q":"Explain how transformer attention mechanism works.","a":"Self-attention computes Query·Key similarity scores, applies softmax for weights, then multiplies by Values. This lets each token attend to all others — capturing long-range dependencies in O(n²).","cat":"technical","diff":"hard","tags":["deep learning","nlp","transformers"]},
    {"q":"What is the difference between batch normalization and layer normalization?","a":"BatchNorm normalizes across batch dimension (good for CNNs). LayerNorm normalizes across features (good for transformers/RNNs, independent of batch size).","cat":"technical","diff":"hard","tags":["deep learning","neural networks"]},
    {"q":"How do you evaluate a recommendation system?","a":"Offline: Precision@K, Recall@K, NDCG, MAP. Online: CTR, conversion rate, A/B test engagement. Also check diversity, novelty, and coverage.","cat":"technical","diff":"medium","tags":["machine learning","recommendation systems"]},
    {"q":"Explain the CAP theorem in distributed systems.","a":"You can only guarantee 2 of 3: Consistency, Availability, Partition tolerance. In practice, partitions happen, so you choose CP (e.g., MongoDB) or AP (e.g., Cassandra).","cat":"technical","diff":"hard","tags":["databases","system design"]},
    {"q":"What are embeddings and why are they useful?","a":"Dense vector representations that capture semantic meaning. Similar items have nearby vectors. Used in NLP (word2vec, BERT), RecSys, and search. Enable similarity computation via cosine distance.","cat":"technical","diff":"easy","tags":["nlp","deep learning","machine learning"]},
    {"q":"How would you design a real-time fraud detection system?","a":"Stream processing (Kafka) → feature engineering (velocity, deviation scores) → online ML model (XGBoost/neural) → rule engine fallback → human review queue. Key: low latency + high recall.","cat":"technical","diff":"hard","tags":["machine learning","system design"]},
    {"q":"What is Docker and why is it important for ML deployment?","a":"Containerization tool that packages code + dependencies into reproducible environments. Critical for ML: ensures training env = production env, enables easy scaling via Kubernetes.","cat":"technical","diff":"easy","tags":["docker","devops","mlops"]},
    {"q":"Explain precision vs recall and when you'd prioritize each.","a":"Precision = of predicted positives, how many are correct. Recall = of actual positives, how many were found. Prioritize precision for spam filters, recall for cancer detection.","cat":"technical","diff":"easy","tags":["machine learning","data science"]},
    {"q":"How does XGBoost differ from Random Forest?","a":"XGBoost: sequential boosting, learns from errors, L1/L2 regularization, handles missing values. RF: parallel bagging, reduces variance. XGBoost typically wins on tabular data; RF is more robust to hyperparameters.","cat":"technical","diff":"medium","tags":["machine learning","xgboost"]},
    {"q":"What is feature engineering and give examples for time series data?","a":"Creating informative features from raw data. Time series examples: lag features, rolling statistics (mean/std), day-of-week encoding, trend decomposition, Fourier features for seasonality.","cat":"technical","diff":"medium","tags":["machine learning","data science","time series"]},
    {"q":"How do you handle missing data in a dataset?","a":"Depends on mechanism (MCAR/MAR/MNAR). Options: drop if <5%, impute (mean/median/KNN/MICE), use models that handle NaN (XGBoost), or create 'is_missing' indicator features.","cat":"technical","diff":"easy","tags":["data science","machine learning"]},
    {"q":"Explain REST API design best practices.","a":"Use nouns for resources (/users), HTTP verbs (GET/POST/PUT/DELETE), proper status codes (200/201/404/500), pagination, versioning (/v1/), and consistent JSON response format.","cat":"technical","diff":"medium","tags":["rest api","web development","fastapi"]},
    {"q":"What is CI/CD and how have you implemented it?","a":"Continuous Integration: auto-run tests on every push. Continuous Deployment: auto-deploy passing builds. I've used GitHub Actions for lint → test → build → deploy pipelines.","cat":"technical","diff":"medium","tags":["devops","ci/cd"]},
    # BEHAVIORAL
    {"q":"Why should we hire you?","a":"I combine strong technical skills in [your domain] with a track record of delivering impact — [specific metric]. I'm a fast learner who thrives in collaborative environments and takes ownership of problems end-to-end.","cat":"behavioral","diff":"easy","tags":["general"]},
    {"q":"Tell me about a time you failed and what you learned.","a":"On [project], I underestimated data quality issues, causing a 2-week delay. I learned to always do thorough EDA first and build data validation pipelines. Now I catch issues before they cascade.","cat":"behavioral","diff":"easy","tags":["general"]},
    {"q":"How do you handle disagreements with team members?","a":"I listen first to understand their perspective, then present data/evidence for my view. If we still disagree, I propose a quick experiment or escalate to the team lead. Outcome > ego.","cat":"behavioral","diff":"easy","tags":["general"]},
    {"q":"Describe a situation where you had to learn something quickly.","a":"When tasked with [new tech], I spent a weekend on documentation + built a small prototype. Within 2 weeks, I was contributing production code. I break learning into: theory → practice → teach others.","cat":"behavioral","diff":"easy","tags":["general"]},
    {"q":"Where do you see yourself in 5 years?","a":"I want to grow into a senior/lead role where I architect end-to-end solutions, mentor junior engineers, and drive technical strategy. I'm excited about [specific area of company].","cat":"behavioral","diff":"easy","tags":["general"]},
    {"q":"Tell me about a time you went above and beyond.","a":"I noticed our model's performance degraded on weekends due to data drift. Without being asked, I built an automated monitoring dashboard that alerted the team, preventing $X in losses.","cat":"behavioral","diff":"easy","tags":["general"]},
    {"q":"How do you prioritize when you have multiple deadlines?","a":"I use impact × urgency matrix. High-impact urgent tasks first, then schedule deep work blocks for important-but-not-urgent items. I communicate proactively if timelines are at risk.","cat":"behavioral","diff":"easy","tags":["general"]},
    # SITUATIONAL
    {"q":"Your model performs well on test data but poorly in production. How would you investigate?","a":"Check for: data drift (distribution shift), feature leakage in training, preprocessing differences, missing features in production, latency-related timeouts. Start with comparing input distributions.","cat":"situational","diff":"medium","tags":["machine learning","mlops"]},
    {"q":"A stakeholder wants you to deploy a model you're not confident about. What do you do?","a":"I'd quantify the risk with metrics, propose a staged rollout (shadow mode → canary → full), set clear rollback criteria, and document my concerns. Data-driven risk assessment over opinions.","cat":"situational","diff":"medium","tags":["general"]},
    {"q":"You discover a critical bug 1 hour before a major release. What's your approach?","a":"Assess severity: if data-corrupting → block release + hotfix. If cosmetic → document + release with known-issue note. Communicate immediately to stakeholders with timeline and options.","cat":"situational","diff":"medium","tags":["general"]},
    {"q":"Your team's API is getting 10x more traffic than expected. How do you scale?","a":"Immediate: add caching (Redis), rate limiting. Short-term: horizontal scaling, load balancer. Medium-term: optimize queries, add CDN, consider async processing for heavy operations.","cat":"situational","diff":"hard","tags":["system design","devops"]},
]

def generate_interview_questions(skills, role, difficulty='medium'):
    """Generate personalized interview questions with answers based on user's skills and target role."""
    skills_lower = set(s.lower() for s in skills)
    role_lower = role.lower()

    scored = []
    for q in QUESTIONS:
        score = 0
        # Skill match
        for tag in q['tags']:
            if tag in skills_lower or any(tag in s for s in skills_lower):
                score += 3
        # Role relevance
        if any(w in role_lower for w in q['tags'] if len(w) > 3):
            score += 2
        if 'general' in q['tags']:
            score += 1
        # Difficulty match
        diff_map = {'easy':1,'medium':2,'hard':3}
        if q['diff'] == difficulty: score += 2
        elif abs(diff_map.get(q['diff'],2) - diff_map.get(difficulty,2)) == 1: score += 1
        score += random.random()
        scored.append((score, q))

    scored.sort(key=lambda x: x[0], reverse=True)

    # Balance categories
    result = []
    counts = {'technical':0,'behavioral':0,'situational':0}
    limits = {'technical':8,'behavioral':4,'situational':3}
    for _, q in scored:
        if counts[q['cat']] < limits[q['cat']]:
            result.append({"question":q['q'],"answer":q['a'],"category":q['cat'],"difficulty":q['diff'],"tip":"Tailor this answer with your specific experience and metrics."})
            counts[q['cat']] += 1
        if len(result) >= 15: break
    return result
