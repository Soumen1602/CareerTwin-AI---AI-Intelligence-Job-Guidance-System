import json
import hashlib
import os
from datetime import datetime
from pathlib import Path

import streamlit as st

DB_DIR = Path("database")
USERS_FILE = DB_DIR / "users.json"
USER_DATA_DIR = DB_DIR / "user_data"


def _ensure_dirs():
    DB_DIR.mkdir(exist_ok=True)
    USER_DATA_DIR.mkdir(exist_ok=True)
    if not USERS_FILE.exists():
        USERS_FILE.write_text("{}")


def _hash_pw(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def _load_users() -> dict:
    _ensure_dirs()
    return json.loads(USERS_FILE.read_text())


def _save_users(users: dict):
    _ensure_dirs()
    USERS_FILE.write_text(json.dumps(users, indent=2))


def init_auth():
    defaults = {"authenticated": False, "username": None}
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def is_authenticated() -> bool:
    return st.session_state.get("authenticated", False)


def get_current_user():
    return st.session_state.get("username")


def logout():
    st.session_state["authenticated"] = False
    st.session_state["username"] = None


def show_login_page() -> bool:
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
                    users = _load_users()
                    if user in users and users[user] == _hash_pw(pw):
                        st.session_state["authenticated"] = True
                        st.session_state["username"] = user
                        st.rerun()
                    else:
                        st.error("Invalid username or password.")

        with tab_signup:
            with st.form("signup_form"):
                new_user = st.text_input("Choose a username")
                new_pw = st.text_input("Choose a password", type="password")
                confirm_pw = st.text_input("Confirm password", type="password")
                if st.form_submit_button("Sign Up", use_container_width=True):
                    if not new_user or not new_pw:
                        st.error("Username and password are required.")
                    elif new_pw != confirm_pw:
                        st.error("Passwords do not match.")
                    else:
                        users = _load_users()
                        if new_user in users:
                            st.error("Username already exists.")
                        else:
                            users[new_user] = _hash_pw(new_pw)
                            _save_users(users)
                            st.success("Account created! Please log in.")

    return is_authenticated()


def save_analysis(username: str, analysis_data: dict):
    _ensure_dirs()
    path = USER_DATA_DIR / f"{username}.json"
    history = json.loads(path.read_text()) if path.exists() else []
    analysis_data["timestamp"] = datetime.now().isoformat()
    history.append(analysis_data)
    path.write_text(json.dumps(history, indent=2))


def get_history(username: str) -> list:
    _ensure_dirs()
    path = USER_DATA_DIR / f"{username}.json"
    if not path.exists():
        return []
    return json.loads(path.read_text())
