# -*- coding: utf-8 -*-
"""
Authentication & Session Management Module — CareerTwinAI
Secured with salted bcrypt password hashing and relational SQLite/SQLAlchemy ORM.
"""

from datetime import datetime
import streamlit as st
import bcrypt

from backend.database.session import init_db, SessionLocal
from backend.database.models import User, AnalysisHistory


def hash_password(password: str) -> str:
    """Hash raw password with salted bcrypt algorithm."""
    pwd_bytes = password.encode("utf-8")[:72]  # Cap at bcrypt 72 byte limit
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(pwd_bytes, salt).decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify raw password against stored bcrypt hash."""
    try:
        pwd_bytes = plain_password.encode("utf-8")[:72]
        hash_bytes = hashed_password.encode("utf-8")
        return bcrypt.checkpw(pwd_bytes, hash_bytes)
    except Exception:
        return False


def init_auth():
    """Initialize Streamlit session state and database tables."""
    init_db()
    defaults = {"authenticated": False, "username": None}
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def is_authenticated() -> bool:
    """Check if session is currently authenticated."""
    return st.session_state.get("authenticated", False)


def get_current_user() -> str:
    """Get currently logged in username."""
    return st.session_state.get("username")


def logout():
    """Clear user authentication session state."""
    st.session_state["authenticated"] = False
    st.session_state["username"] = None


def register_user(username: str, password: str) -> tuple[bool, str]:
    """Register a new user in the database."""
    username_clean = username.strip()
    if not username_clean or not password:
        return False, "Username and password are required."

    db = SessionLocal()
    try:
        existing = db.query(User).filter(User.username == username_clean).first()
        if existing:
            return False, "Username already exists."

        hashed_pw = hash_password(password)
        new_user = User(username=username_clean, password_hash=hashed_pw)
        db.add(new_user)
        db.commit()
        return True, "Account created successfully!"
    except Exception as e:
        db.rollback()
        return False, f"Registration failed: {str(e)}"
    finally:
        db.close()


def authenticate_user(username: str, password: str) -> bool:
    """Verify user login credentials against database."""
    username_clean = username.strip()
    if not username_clean or not password:
        return False

    db = SessionLocal()
    try:
        user = db.query(User).filter(User.username == username_clean).first()
        if user and verify_password(password, user.password_hash):
            return True
        return False
    finally:
        db.close()


def show_login_page() -> bool:
    """Render Login / Signup forms in Streamlit UI."""
    if is_authenticated():
        return True

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("## 🔐 Welcome to CareerTwinAI")
        st.markdown("Sign in or create an account to continue.")

        tab_login, tab_signup = st.tabs(["Login", "Sign Up"])

        with tab_login:
            with st.form("login_form"):
                user = st.text_input("Username")
                pw = st.text_input("Password", type="password")
                if st.form_submit_button("Login", use_container_width=True):
                    if authenticate_user(user, pw):
                        st.session_state["authenticated"] = True
                        st.session_state["username"] = user.strip()
                        st.rerun()
                    else:
                        st.error("Invalid username or password.")

        with tab_signup:
            with st.form("signup_form"):
                new_user = st.text_input("Choose a username")
                new_pw = st.text_input("Choose a password", type="password")
                confirm_pw = st.text_input("Confirm password", type="password")
                if st.form_submit_button("Sign Up", use_container_width=True):
                    if new_pw != confirm_pw:
                        st.error("Passwords do not match.")
                    else:
                        success, msg = register_user(new_user, new_pw)
                        if success:
                            st.success(msg)
                        else:
                            st.error(msg)

    return is_authenticated()


def save_analysis(username: str, analysis_data: dict):
    """Save resume analysis record to relational database."""
    if not username:
        return

    db = SessionLocal()
    try:
        user = db.query(User).filter(User.username == username).first()
        if not user:
            return

        record = AnalysisHistory(
            user_id=user.id,
            filename=analysis_data.get("filename", "resume.pdf"),
            ats_score=int(analysis_data.get("ats_score", 0)),
            grade=str(analysis_data.get("grade", "B")),
            skills_count=int(analysis_data.get("skills_count", 0)),
            created_at=datetime.utcnow()
        )
        db.add(record)
        db.commit()
    except Exception:
        db.rollback()
    finally:
        db.close()


def get_history(username: str) -> list:
    """Retrieve user's analysis history from relational database."""
    if not username:
        return []

    db = SessionLocal()
    try:
        user = db.query(User).filter(User.username == username).first()
        if not user:
            return []

        history_records = (
            db.query(AnalysisHistory)
            .filter(AnalysisHistory.user_id == user.id)
            .order_by(AnalysisHistory.created_at.desc())
            .all()
        )

        return [
            {
                "filename": r.filename,
                "date": r.created_at.strftime("%Y-%m-%d %H:%M"),
                "ats_score": r.ats_score,
                "grade": r.grade,
                "skills_count": r.skills_count
            }
            for r in history_records
        ]
    finally:
        db.close()
