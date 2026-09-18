"""CareerTwinAI — v5 Professional UI"""
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

st.set_page_config(page_title="CareerTwinAI", page_icon="🧬", layout="wide")

from backend.parser import extract_text
from backend.skill_extractor import extract_skills_from_text, get_all_skills_flat, categorize_skills
from backend.ner_extractor import extract_resume_profile
from backend.similarity_engine import match_jobs, get_job_categories
from backend.jd_matcher import compare_resume_with_jd
from backend.resume_strength import calculate_resume_strength
from backend.career_recommender import recommend_careers
from backend.learning_roadmap import generate_learning_roadmap, estimate_total_learning_time
from backend.scoring_engine import calculate_ats_score
from backend.salary_predictor import predict_salary
from backend.market_insights import get_trending_skills, get_industry_insights
from backend.gemini_analyzer import analyze_resume_quality, generate_career_advice, is_available as gemini_ok
from backend.interview_generator import generate_interview_questions
from backend.bullet_improver import analyze_bullets
from backend.auth import init_auth, show_login_page, is_authenticated, get_current_user, logout, save_analysis, get_history
from ui_components import render_metric_card, render_gauge, render_skill_tags, render_glass_card, render_progress_bar

# === CSS — NOTE: no * selector to preserve Material Icons ===
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
html, body, [class*="css"], p, div, span, h1, h2, h3, h4, h5, h6, li, td, th, label, input, textarea, button {font-family:'Inter',sans-serif}
.main .block-container{padding:1rem 2rem;max-width:1300px}
.glass-card{background:linear-gradient(135deg,rgba(6,28,30,0.85),rgba(15,35,40,0.7));border:1px solid rgba(6,182,212,0.12);border-radius:16px;padding:1.5rem;margin-bottom:1rem;backdrop-filter:blur(20px);box-shadow:0 4px 24px rgba(0,0,0,0.25);transition:all 0.3s}
.glass-card:hover{border-color:rgba(6,182,212,0.35);transform:translateY(-1px)}
.hero-title{font-size:2.6rem;font-weight:900;line-height:1.15;margin-bottom:0.3rem;background:linear-gradient(135deg,#06b6d4,#10b981,#34d399);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.stitle{font-size:1.05rem;font-weight:700;color:#e2e8f0;margin:1.2rem 0 0.6rem}
.metric-card{background:linear-gradient(145deg,rgba(6,28,30,0.9),rgba(15,35,40,0.7));border:1px solid rgba(6,182,212,0.1);border-radius:16px;padding:1.2rem 1rem;text-align:center}
.metric-icon{font-size:1.5rem;margin-bottom:4px}
.metric-value{font-size:1.6rem;font-weight:800;background:linear-gradient(135deg,#06b6d4,#10b981);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.metric-label{font-size:0.68rem;color:#64748b;text-transform:uppercase;letter-spacing:1.5px;margin-top:4px;font-weight:600}
.gauge-container{text-align:center;padding:0.8rem}
.gauge-ring{width:100px;height:100px;border-radius:50%;margin:0 auto 6px;display:flex;align-items:center;justify-content:center}
.gauge-inner{width:78px;height:78px;border-radius:50%;background:#061c1e;display:flex;align-items:center;justify-content:center}
.gauge-label{font-size:0.75rem;color:#94a3b8;font-weight:500}
.skill-tags-wrap{display:flex;flex-wrap:wrap;gap:5px;margin:4px 0}
.skill-tag{display:inline-flex;padding:4px 12px;border-radius:8px;font-size:0.74rem;font-weight:600}
.skill-match{background:rgba(16,185,129,0.12);color:#34d399;border:1px solid rgba(16,185,129,0.25)}
.skill-missing{background:rgba(251,191,36,0.08);color:#fbbf24;border:1px solid rgba(251,191,36,0.2)}
.skill-extra{background:rgba(6,182,212,0.08);color:#22d3ee;border:1px solid rgba(6,182,212,0.2)}
.tip-card{background:rgba(6,28,30,0.6);border-left:3px solid #10b981;border-radius:0 12px 12px 0;padding:0.9rem 1.1rem;margin:6px 0}
.progress-bar{background:rgba(15,35,40,0.8);border-radius:6px;height:8px;overflow:hidden}
.progress-fill{height:100%;border-radius:6px;transition:width 1s ease}
.salary-card{background:linear-gradient(135deg,rgba(16,185,129,0.08),rgba(6,182,212,0.06));border:1px solid rgba(16,185,129,0.2);border-radius:16px;padding:1.5rem;text-align:center}
.salary-amount{font-size:2.2rem;font-weight:900;background:linear-gradient(135deg,#10b981,#06b6d4);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.trend-bar{display:flex;align-items:center;gap:10px;padding:8px 12px;margin:4px 0;background:rgba(6,28,30,0.4);border-radius:10px;border:1px solid rgba(6,182,212,0.06)}
.trend-name{flex:1;font-size:0.82rem;color:#cbd5e1;font-weight:500}
.trend-badge{font-size:0.7rem;font-weight:700;padding:2px 8px;border-radius:4px}
.job-card{background:linear-gradient(135deg,rgba(6,28,30,0.7),rgba(15,35,40,0.5));border:1px solid rgba(6,182,212,0.1);border-radius:14px;padding:1.2rem;margin:8px 0;transition:all 0.3s}
.job-card:hover{border-color:rgba(16,185,129,0.3);transform:translateX(4px)}
.job-title{font-weight:700;color:#e2e8f0;font-size:1rem}
.job-meta{font-size:0.78rem;color:#64748b;margin:4px 0}
.job-score{font-size:1.4rem;font-weight:800;background:linear-gradient(135deg,#10b981,#06b6d4);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.bullet-row{display:flex;gap:12px;padding:12px;margin:6px 0;background:rgba(6,28,30,0.4);border-radius:12px;border:1px solid rgba(6,182,212,0.06);align-items:flex-start}
.bullet-score{min-width:48px;height:48px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:0.9rem}
.bullet-content{flex:1}
.bullet-original{color:#94a3b8;font-size:0.82rem;text-decoration:line-through;margin-bottom:4px}
.bullet-improved{color:#34d399;font-size:0.85rem;font-weight:500}
.bullet-issues{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}
.bullet-issue{font-size:0.65rem;padding:2px 8px;border-radius:4px;background:rgba(251,191,36,0.1);color:#fbbf24}
.q-card{background:rgba(6,28,30,0.5);border:1px solid rgba(6,182,212,0.1);border-radius:12px;padding:1rem;margin:8px 0}
.q-cat{font-size:0.6rem;font-weight:700;text-transform:uppercase;letter-spacing:1px;padding:2px 8px;border-radius:4px;display:inline-block}
.q-answer{background:rgba(16,185,129,0.06);border:1px solid rgba(16,185,129,0.12);border-radius:8px;padding:8px 12px;margin-top:6px;font-size:0.82rem;color:#94a3b8}
.stTabs [data-baseweb="tab-list"]{gap:4px;background:rgba(6,28,30,0.6);padding:4px;border-radius:12px;border:1px solid rgba(6,182,212,0.08)}
.stTabs [data-baseweb="tab"]{background:transparent;border-radius:10px;padding:8px 14px;color:#64748b;font-weight:600;font-size:0.8rem;border:none}
.stTabs [aria-selected="true"]{background:rgba(6,182,212,0.15)!important;color:#e2e8f0!important}
section[data-testid="stSidebar"]{background:linear-gradient(180deg,#030f10,#061c1e);border-right:1px solid rgba(6,182,212,0.06)}
div[data-testid="stExpander"]{border:1px solid rgba(6,182,212,0.1);border-radius:12px;overflow:hidden;background:rgba(6,28,30,0.3)}
#MainMenu,footer,header{visibility:hidden}
</style>""", unsafe_allow_html=True)

init_auth()

# SIDEBAR
with st.sidebar:
    st.markdown('<div class="hero-title" style="font-size:1.5rem">🧬 CareerTwinAI</div>', unsafe_allow_html=True)
    st.caption("AI Career Intelligence Platform")
    st.markdown("---")
    if is_authenticated():
        st.success(f"👤 {get_current_user()}", icon="✅")
        if st.button("Logout", key="lo"): logout(); st.rerun()
    else:
        st.info("Login to save history", icon="👤")
    st.markdown("---")
    uploaded_file = st.file_uploader("📄 Upload Resume", type=["pdf", "docx"])
    st.markdown("---")
    from api_client import is_backend_online
    if is_backend_online(): st.success("FastAPI REST Backend (Port 8000)", icon="⚡")
    else: st.info("Standalone Mode (In-Process)", icon="⚡")
    if gemini_ok(): st.success("Gemini AI Connected", icon="🤖")
    else: st.info("Add GEMINI_API_KEY in .env", icon="🤖")

# LANDING
if not uploaded_file:
    if not is_authenticated():
        show_login_page()
    st.markdown('<div class="hero-title">AI Career Intelligence Platform</div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#64748b;margin-bottom:1.5rem">Upload your resume for real-time AI analysis.</p>', unsafe_allow_html=True)
    c1,c2,c3,c4,c5,c6 = st.columns(6)
    for col,(ic,t,d) in zip([c1,c2,c3,c4,c5,c6],[("🎯","Jobs","AI Match"),("📋","ATS","7-dim"),("✏️","Bullets","STAR"),("🎤","Interview","Q&A"),("💰","Salary","XGBoost"),("📈","Trends","2026")]):
        with col: render_glass_card(f"<div style='text-align:center'><div style='font-size:1.6rem'>{ic}</div><div style='font-weight:700;color:#e2e8f0;font-size:0.82rem;margin:4px 0'>{t}</div><div style='font-size:0.68rem;color:#64748b'>{d}</div></div>")
    if is_authenticated():
        hist = get_history(get_current_user())
        if hist:
            st.markdown('<div class="stitle">📂 History</div>', unsafe_allow_html=True)
            for h in hist[-5:]: render_glass_card(f"<b>{h.get('filename','')}</b> · {h.get('date','')} · ATS: {h.get('ats_score','')}%")
    st.stop()

# PROCESS
resume_text = extract_text(uploaded_file)
if not resume_text.strip(): st.error("Could not extract text."); st.stop()

with st.spinner("🧬 Analyzing your resume..."):
    skills = extract_skills_from_text(resume_text, get_all_skills_flat())
    profile = extract_resume_profile(resume_text, skills)
    strength = calculate_resume_strength(resume_text, profile)
    ats = calculate_ats_score(resume_text)
    skills_cat = categorize_skills(skills)
    bullets = analyze_bullets(resume_text)

if is_authenticated():
    import datetime
    save_analysis(get_current_user(), {"filename": uploaded_file.name, "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), "ats_score": ats['total_score'], "grade": strength['grade']})

# TABS
tab1,tab2,tab3,tab4,tab5,tab6,tab7 = st.tabs(["📊 Dashboard","🎯 Jobs","📝 JD Match","✏️ Bullets","🎤 Interview","💰 Salary","💡 Tips"])

# === TAB 1 ===
with tab1:
    st.markdown('<div class="stitle">📊 Resume Intelligence Report</div>', unsafe_allow_html=True)
    c1,c2,c3,c4,c5 = st.columns(5)
    with c1: render_metric_card("Skills", str(len(skills)), "🔧")
    with c2: render_metric_card("Experience", f"{profile['experience']['years']}+ yrs", "💼")
    with c3: render_metric_card("ATS Score", f"{ats['total_score']}%", "📋")
    with c4: render_metric_card("Grade", strength['grade'], "⭐")
    with c5: render_metric_card("Bullets", str(len(bullets)), "✏️")
    cl,cr = st.columns([3,2])
    with cl:
        st.markdown('<div class="stitle">📈 Strength Radar</div>', unsafe_allow_html=True)
        dims = {"Skills":strength["skill_score"],"Experience":strength["experience_score"],"Education":strength["education_score"],"Projects":strength["project_score"],"Certs":strength["certification_score"],"Format":strength["format_score"]}
        fig = go.Figure(go.Scatterpolar(r=list(dims.values()),theta=list(dims.keys()),fill='toself',fillcolor='rgba(16,185,129,0.1)',line=dict(color='#10b981',width=2.5),marker=dict(size=6,color='#34d399')))
        fig.update_layout(polar=dict(bgcolor='rgba(0,0,0,0)',radialaxis=dict(visible=True,range=[0,100],tickfont=dict(size=9,color='#475569'),gridcolor='rgba(6,182,212,0.06)'),angularaxis=dict(tickfont=dict(size=11,color='#cbd5e1'),gridcolor='rgba(6,182,212,0.06)')),paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',margin=dict(l=50,r=50,t=15,b=15),height=300,showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    with cr:
        st.markdown('<div class="stitle">🔧 Skills Extracted</div>', unsafe_allow_html=True)
        for cat, cs in list(skills_cat.items())[:5]:
            st.markdown(f"<span style='font-size:0.75rem;font-weight:700;color:#64748b'>{cat}</span>", unsafe_allow_html=True)
            render_skill_tags(cs[:6], "skill-match")
    st.markdown('<div class="stitle">👤 Profile</div>', unsafe_allow_html=True)
    p1,p2,p3 = st.columns(3)
    c = profile.get("contact",{})
    with p1: render_glass_card(f"<span style='font-size:0.7rem;color:#64748b'>CONTACT</span><br><b style='color:#e2e8f0'>{c.get('name','—')}</b><br><span style='color:#94a3b8;font-size:0.85rem'>{c.get('email','—')}</span>")
    edu = profile.get("education",{}).get("degrees",[])
    with p2: render_glass_card(f"<span style='font-size:0.7rem;color:#64748b'>EDUCATION</span><br><span style='color:#e2e8f0;font-size:0.85rem'>{'<br>'.join([d.get('raw','')[:55] for d in edu[:2]]) if edu else 'Not detected'}</span>")
    certs = profile.get("certifications",[])
    with p3: render_glass_card(f"<span style='font-size:0.7rem;color:#64748b'>CERTIFICATIONS</span><br><span style='color:#e2e8f0;font-size:0.85rem'>{'<br>'.join(['✅ '+x[:50] for x in certs[:3]]) if certs else 'None detected'}</span>")

# === TAB 2: JOBS — Professional Cards ===
with tab2:
    st.markdown('<div class="stitle">🎯 Semantic Job Matching</div>', unsafe_allow_html=True)
    st.caption("87% accuracy — Sentence-Transformers + Skill Overlap + Experience Fit")
    fc1,fc2 = st.columns([3,1])
    with fc1: cat = st.selectbox("Category", get_job_categories(), key="jc")
    with fc2: topn = st.selectbox("Top", [5,10,15], index=1, key="tn")
    with st.spinner("Matching..."): tj = match_jobs(resume_text, skills, profile["experience"]["years"], topn, cat)
    if tj.empty: st.warning("No jobs found.")
    else:
        # Bar chart
        fig = px.bar(tj, x="match_score", y="title", orientation='h', color="match_score",
            color_continuous_scale=["#064e3b","#059669","#10b981","#34d399"],
            text=tj["match_score"].apply(lambda x: f"{x*100:.1f}%"))
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',xaxis=dict(title="",tickformat=".0%",gridcolor='rgba(6,182,212,0.05)'),yaxis=dict(title="",autorange="reversed",tickfont=dict(size=11)),coloraxis_showscale=False,margin=dict(l=10,r=30,t=5,b=30),height=max(260,len(tj)*36))
        fig.update_traces(textposition="outside",textfont=dict(color="#34d399",size=11))
        st.plotly_chart(fig, use_container_width=True)
        # Professional Job Cards (no expanders)
        st.markdown('<div class="stitle">📋 Match Details</div>', unsafe_allow_html=True)
        for i, row in tj.iterrows():
            score_pct = row['match_score']*100
            sc = "#10b981" if score_pct>=60 else "#fbbf24" if score_pct>=40 else "#f87171"
            jsk = [s.strip().lower() for s in row["skills"].split(",")]
            matched = [s for s in skills if s.lower() in jsk]
            missing = row.get("missing_skills",[])
            desc = row.get('description','') or ''
            sal = row.get('salary_range','') or ''
            st.markdown(f"""<div class="job-card">
                <div style="display:flex;justify-content:space-between;align-items:center">
                    <div><span class="job-title">{row['title']}</span><br><span class="job-meta">{row.get('category','')} · Skill: {row['skill_match_score']*100:.0f}% · Exp: {row['experience_fit']*100:.0f}%{' · '+sal if sal else ''}</span></div>
                    <div style="text-align:right"><div class="job-score">{score_pct:.1f}%</div><div style="font-size:0.65rem;color:#64748b">MATCH</div></div>
                </div>
                {f'<div style="color:#64748b;font-size:0.78rem;margin:6px 0">{desc[:120]}</div>' if desc else ''}
            </div>""", unsafe_allow_html=True)
            # Skill tags inline
            tc1,tc2 = st.columns(2)
            with tc1: render_skill_tags(matched[:6],"skill-match") if matched else None
            with tc2: render_skill_tags(missing[:6],"skill-missing") if missing else st.caption("✅ All skills matched")

# === TAB 3: JD COMPARE ===
with tab3:
    st.markdown('<div class="stitle">📝 Resume vs Job Description</div>', unsafe_allow_html=True)
    jd = st.text_area("Paste Job Description:", height=150, placeholder="Paste a full job description...")
    if jd and len(jd) > 50:
        with st.spinner("Analyzing..."): r = compare_resume_with_jd(resume_text, jd)
        vc = r['verdict_color']
        st.markdown(f"""<div style="text-align:center;padding:1.5rem;border-radius:16px;background:linear-gradient(135deg,{vc}12,{vc}06);border:1px solid {vc}30;margin:1rem 0">
            <div style="font-size:1.2rem;font-weight:700;color:{vc}">{r['verdict_text']}</div>
            <div style="font-size:3rem;font-weight:900;color:{vc};margin:6px 0">{r['final_score']*100:.1f}%</div>
        </div>""", unsafe_allow_html=True)
        s1,s2,s3,s4 = st.columns(4)
        with s1: render_gauge(r['semantic_score']*100,"Semantic","#10b981")
        with s2: render_gauge(r['skill_match_ratio']*100,"Skills","#06b6d4")
        with s3: render_gauge(r['keyword_overlap']*100,"Keywords","#fbbf24")
        with s4: render_gauge(r['ats_score'],"ATS","#f472b6")
        k1,k2 = st.columns(2)
        with k1: st.markdown(f"**✅ Matched ({len(r['matched_skills'])}):**"); render_skill_tags(r['matched_skills'][:12],"skill-match")
        with k2: st.markdown(f"**❌ Missing ({len(r['missing_skills'])}):**"); render_skill_tags(r['missing_skills'][:12],"skill-missing")

# === TAB 4: BULLET FIX — Compact Direct View ===
with tab4:
    st.markdown('<div class="stitle">✏️ Bullet Point Analyzer</div>', unsafe_allow_html=True)
    st.caption("STAR format analysis — shows all issues at a glance with improved versions")
    if not bullets:
        st.info("No bullet points detected.")
    else:
        avg = sum(b['score'] for b in bullets)/len(bullets)
        st.markdown(f"**{len(bullets)} bullets** · Average Impact: **{avg:.0f}/100**")
        for b in bullets:
            sc = b['score']
            bg = "rgba(16,185,129,0.15)" if sc>=70 else "rgba(251,191,36,0.12)" if sc>=40 else "rgba(244,63,94,0.12)"
            tc = "#10b981" if sc>=70 else "#fbbf24" if sc>=40 else "#f87171"
            issues_html = "".join(f'<span class="bullet-issue">{iss}</span>' for iss in b['issues']) if b['issues'] else '<span class="bullet-issue" style="background:rgba(16,185,129,0.1);color:#34d399">Good</span>'
            st.markdown(f"""<div class="bullet-row">
                <div class="bullet-score" style="background:{bg};color:{tc}">{sc}</div>
                <div class="bullet-content">
                    <div class="bullet-original">{b['original']}</div>
                    <div class="bullet-improved">→ {b['improved']}</div>
                    <div class="bullet-issues">{issues_html}</div>
                </div>
            </div>""", unsafe_allow_html=True)

# === TAB 5: INTERVIEW — With Answers ===
with tab5:
    st.markdown('<div class="stitle">🎤 Interview Question Generator</div>', unsafe_allow_html=True)
    st.caption("Personalized questions based on YOUR skills · Includes smart answers")
    role_input = st.text_input("Target Role:", placeholder="e.g. Data Scientist, ML Engineer")
    diff = st.select_slider("Difficulty", ["easy","medium","hard"], value="medium", key="diff")
    if role_input:
        questions = generate_interview_questions(skills, role_input, diff)
        for i, q in enumerate(questions):
            cat_colors = {"technical":("#22d3ee","rgba(6,182,212,0.12)"),"behavioral":("#34d399","rgba(16,185,129,0.12)"),"situational":("#fbbf24","rgba(251,191,36,0.12)")}
            tc, bg = cat_colors.get(q['category'],("#94a3b8","rgba(100,100,100,0.1)"))
            st.markdown(f"""<div class="q-card">
                <span class="q-cat" style="background:{bg};color:{tc}">{q['category']}</span>
                <span class="q-cat" style="background:rgba(100,100,100,0.1);color:#64748b;margin-left:4px">{q['difficulty']}</span>
                <div style="color:#e2e8f0;font-weight:600;margin:6px 0;font-size:0.92rem">Q{i+1}. {q['question']}</div>
                <div class="q-answer">💡 <b>Smart Answer:</b> {q['answer']}</div>
            </div>""", unsafe_allow_html=True)
    else:
        st.info("Enter a target role to generate personalized interview questions with answers.")

# === TAB 6: SALARY & TRENDS ===
with tab6:
    st.markdown('<div class="stitle">💰 Salary Prediction</div>', unsafe_allow_html=True)
    best_cat = None
    try:
        tj_t = match_jobs(resume_text, skills, profile["experience"]["years"], 1)
        if not tj_t.empty: best_cat = tj_t.iloc[0].get("category")
    except: pass
    sal = predict_salary(skills, profile["experience"]["years"], best_cat)
    sc1,sc2 = st.columns([2,1])
    with sc1:
        st.markdown(f"""<div class="salary-card">
            <div style="font-size:0.72rem;color:#64748b;text-transform:uppercase;letter-spacing:1.5px">Predicted Annual Salary</div>
            <div class="salary-amount">${sal['predicted_low']:,} — ${sal['predicted_high']:,}</div>
            <div style="color:#94a3b8;margin-top:6px">{sal['level']} · {sal['category']} · {sal['model']}</div>
        </div>""", unsafe_allow_html=True)
    with sc2:
        st.markdown("**Feature Importance**")
        for f, imp in sal['feature_importance'].items():
            if imp > 0: render_progress_bar(f, imp, 100, "#10b981")
    if sal['premium_skills']:
        st.markdown('<div class="stitle">💎 Premium Skills</div>', unsafe_allow_html=True)
        for ps in sal['premium_skills']:
            st.markdown(f"""<div class="trend-bar"><span class="trend-name">{ps['skill'].title()}</span><span class="trend-badge" style="background:rgba(16,185,129,0.15);color:#34d399">+${ps['premium']:,}/yr</span></div>""", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown('<div class="stitle">📈 Market Trends 2026</div>', unsafe_allow_html=True)
    trends = get_trending_skills()
    fig = go.Figure(go.Bar(y=[t['skill'] for t in trends],x=[t['demand'] for t in trends],orientation='h',marker=dict(color=[t['demand'] for t in trends],colorscale=["#064e3b","#059669","#10b981","#34d399"]),text=[t['growth'] for t in trends],textposition='outside',textfont=dict(color='#34d399',size=10)))
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',xaxis=dict(title="Demand",gridcolor='rgba(6,182,212,0.05)',range=[0,115]),yaxis=dict(autorange="reversed",tickfont=dict(size=10)),margin=dict(l=10,r=50,t=5,b=30),height=420)
    st.plotly_chart(fig,use_container_width=True)

# === TAB 7: TIPS ===
with tab7:
    st.markdown('<div class="stitle">📋 ATS Compatibility</div>', unsafe_allow_html=True)
    a1,a2 = st.columns([1,3])
    ac = "#10b981" if ats['total_score']>=75 else "#fbbf24" if ats['total_score']>=50 else "#f87171"
    with a1: render_gauge(ats['total_score'], f"ATS {ats['grade']}", ac)
    with a2:
        for cn, cd in ats['checks'].items(): render_progress_bar(cn, cd['score'], cd['max'])
    st.markdown("---")
    st.markdown('<div class="stitle">💡 Improvement Tips</div>', unsafe_allow_html=True)
    for tip in strength['tips']:
        pc = "#f87171" if tip['priority']=="High" else "#fbbf24" if tip['priority']=="Medium" else "#10b981"
        st.markdown(f"""<div class="tip-card" style="border-left-color:{pc}">
            <div style="display:flex;justify-content:space-between"><b>{tip['icon']} {tip['category']}</b><span style="color:{pc};font-size:0.7rem;font-weight:700">{tip['priority']}</span></div>
            <div style="color:#cbd5e1;margin:4px 0;font-size:0.86rem">{tip['tip']}</div>
            <div style="color:#64748b;font-size:0.78rem">💡 {tip['action']}</div>
        </div>""", unsafe_allow_html=True)
    if gemini_ok():
        st.markdown("---")
        if st.button("🧠 AI Resume Review", key="ai_r"):
            with st.spinner("AI analyzing..."):
                air = analyze_resume_quality(resume_text)
            if not air.get("is_fallback"):
                st.markdown(f"*{air.get('summary','')}*")
                s1,s2 = st.columns(2)
                with s1:
                    for s in air.get("strengths",[]): st.markdown(f"- ✅ {s}")
                with s2:
                    for w in air.get("weaknesses",[]): st.markdown(f"- ⚠️ {w}")