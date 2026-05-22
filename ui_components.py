"""CareerTwinAI — Premium UI Components (Emerald Theme)"""
import streamlit as st

def render_metric_card(label, value, icon="📊"):
    st.markdown(f"""<div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-label">{label}</div>
    </div>""", unsafe_allow_html=True)

def render_gauge(score, label, color="#10b981"):
    pct = min(max(score, 0), 100)
    st.markdown(f"""<div class="gauge-container">
        <div class="gauge-ring" style="background:conic-gradient({color} {pct*3.6}deg, rgba(15,35,40,0.5) 0deg)">
            <div class="gauge-inner"><span style="color:{color};font-size:1.6rem;font-weight:800">{pct:.0f}%</span></div>
        </div>
        <div class="gauge-label">{label}</div>
    </div>""", unsafe_allow_html=True)

def render_skill_tags(skills, tag_class="skill-match"):
    if not skills: return
    html = "".join(f'<span class="skill-tag {tag_class}">{s}</span>' for s in skills)
    st.markdown(f'<div class="skill-tags-wrap">{html}</div>', unsafe_allow_html=True)

def render_glass_card(content_html):
    st.markdown(f'<div class="glass-card">{content_html}</div>', unsafe_allow_html=True)

def render_progress_bar(label, score, max_score=100, color="#10b981"):
    pct = min(score / max_score * 100, 100)
    st.markdown(f"""<div style="margin:6px 0">
        <div style="display:flex;justify-content:space-between;font-size:0.8rem;margin-bottom:3px">
            <span style="color:#cbd5e1">{label}</span><span style="color:{color};font-weight:700">{score:.0f}/{max_score}</span>
        </div>
        <div class="progress-bar"><div class="progress-fill" style="width:{pct:.0f}%;background:linear-gradient(90deg,{color},#06b6d4)"></div></div>
    </div>""", unsafe_allow_html=True)
