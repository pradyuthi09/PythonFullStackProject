import sys
import os
import streamlit as st
from datetime import datetime
import re
import plotly.express as px

# Add parent & src paths
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from src.db import (
    list_roles,
    get_role_description,
    list_resumes_by_user,
    get_user_by_email,
    create_user
)
from src.logic import ResumesLogic

# ---------------- CONFIG ----------------
st.set_page_config(page_title="CareerFit Analyzer", layout="wide", page_icon="🎯")

# ---------------- SESSION DEFAULTS ----------------
if "page" not in st.session_state:
    st.session_state.page = "Home"

if "user_id" not in st.session_state:
    st.session_state.user_id = None

# ---------------- TOP BANNER ----------------
st.markdown(
    """
    <div style='background-color:#007bff;color:white;padding:20px;border-radius:10px;text-align:center'>
        <h1>CareerFit</h1>
        <p>Your AI-powered Resume & Career Analyzer</p>
    </div>
    <br>
    """,
    unsafe_allow_html=True
)

# ---------------- SIDEBAR NAVIGATION ----------------
st.sidebar.title("Navigate")
if st.session_state.user_id:
    page_options = ["Analyze Resume", "Dashboard"]
else:
    page_options = ["Home", "Login", "Register"]

page_choice = st.sidebar.radio("📂 Go to", page_options, index=page_options.index(st.session_state.page))
st.session_state.page = page_choice

# ---------------- HOME ----------------
if st.session_state.page == "Home":
    st.markdown("### Welcome to CareerFit!")
    st.info("Please **Login** if you have an account or **Register** to get started.")

# ---------------- REGISTER ----------------
elif st.session_state.page == "Register":
    st.subheader("📝 Register")
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register"):
        if not (name and email and password):
            st.error("Please fill all fields.")
        else:
            existing_user = get_user_by_email(email)
            if existing_user:
                st.warning("User already exists! Please login.")
            else:
                create_user(name, email, password)
                st.success("Account created! You can now login.")
                st.session_state.page = "Login"
                st.session_state._rerun = not st.session_state.get("_rerun", False)

# ---------------- LOGIN ----------------
elif st.session_state.page == "Login":
    st.subheader("🔐 Login")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if email and password:
            user = get_user_by_email(email)
            if user and user["password"] == password:
                st.session_state.user_id = email
                st.success(f"Welcome, {email.split('@')[0].capitalize()}!")
                st.session_state.page = "Analyze Resume"
                st.session_state._rerun = not st.session_state.get("_rerun", False)
            else:
                st.error("Invalid email or password.")
        else:
            st.warning("Enter both email and password.")

# ---------------- RESUME ANALYZER ----------------
elif st.session_state.page == "Analyze Resume":
    if not st.session_state.user_id:
        st.warning("Please login first.")
        st.stop()

    st.subheader(f"📄 Resume Analyzer — {st.session_state.user_id.split('@')[0].capitalize()}")

    roles = list_roles()
    role_names = [r["role_name"] for r in roles]
    selected_role = st.selectbox("🎯 Select Target Role", role_names)

    if selected_role:
        role = next((r for r in roles if r["role_name"] == selected_role), None)
        desc = get_role_description(selected_role)

        if desc:
            st.markdown(f"""
                <div style='background:#f8f9fa;padding:20px;border-left:6px solid #007bff;
                            border-radius:10px;margin-top:15px;color:#212529'>
                    <h4 style='color:#0056b3;'>📘 Role Overview:</h4>
                    <p style='font-size:16px;'>{desc['job_description']}</p>
                    <h4 style='color:#0056b3;'>🧭 Key Responsibilities:</h4>
                    <ul style='font-size:15px;'>
                        {''.join([f'<li>{r.strip()}</li>' for r in desc['role_responsibilities'].split(',')])}
                    </ul>
                </div>
                """, unsafe_allow_html=True)

        uploaded_file = st.file_uploader("📤 Upload Your Resume (PDF/TXT)", type=["pdf", "txt"])
        logic = ResumesLogic()

        if uploaded_file and st.button("Analyze Resume"):
            try:
                resume_text = uploaded_file.read().decode("utf-8", errors="ignore")
            except:
                st.error("Unable to read file.")
                st.stop()

            # Process resume
            result = logic.process_resume(
                user_id=st.session_state.user_id,
                filename=uploaded_file.name,
                filepath=f"uploads/{uploaded_file.name}",
                role_id=role["id"],
                resume_text=resume_text
            )

            st.markdown("---")
            st.subheader("📊 Resume Summary")
            st.metric("🎯 Resume Score", f"{result['resume_score']} / 100")

            # Found Skills
            st.markdown("### ✅ Found Skills")
            st.markdown(
                "".join([
                    f"<button style='background-color:#d4edda;padding:6px 12px;"
                    f"border:none;border-radius:8px;margin:4px;font-size:14px;'>{s}</button>"
                    for s in result['found_skills']
                ]),
                unsafe_allow_html=True
            )

            # Missing Skills
            st.markdown("### ⚠️ Missing Skills")
            st.markdown(
                "".join([
                    f"<button style='background-color:#ffcccc;color:black;padding:6px 12px;"
                    f"border:none;border-radius:8px;margin:4px;font-size:14px;'>{s}</button>"
                    for s in result['missing_skills']
                ]),
                unsafe_allow_html=True
            )

            # Course Recommendations
            if result['missing_skills']:
                st.markdown("### 📚 Recommended Courses")
                for skill in result['missing_skills']:
                    youtube = f"https://www.youtube.com/results?search_query={skill}+course"
                    coursera = f"https://www.coursera.org/search?query={skill}"
                    udemy = f"https://www.udemy.com/courses/search/?q={skill}"
                    st.markdown(
                        f"- 🎓 **{skill.capitalize()}**: "
                        f"[YouTube]({youtube}) | [Coursera]({coursera}) | [Udemy]({udemy})"
                    )

            # Feedback & Suggestions
            st.markdown(f"### 💬 Feedback\n{result['feedback']}")

            # Suggested Roles
            st.markdown("### 🎯 Suggested Roles Based on Skills")
            for job in result['job_suggestions']:
                st.markdown(f"- 💼 {job}")

            st.caption(f"Last analyzed on {datetime.now().strftime('%d %b %Y, %I:%M %p')}")

# ---------------- DASHBOARD ----------------
elif st.session_state.page == "Dashboard":
    if not st.session_state.user_id:
        st.warning("Please login first.")
        st.stop()

    st.subheader(f"📊 Dashboard — {st.session_state.user_id.split('@')[0].capitalize()}")
    resumes = list_resumes_by_user(st.session_state.user_id)

    if not resumes:
        st.info("No resumes analyzed yet.")
    else:
        resumes_sorted = sorted(resumes, key=lambda x: x["id"], reverse=True)
        st.markdown("### 📂 Analyzed Resumes")
        for r in resumes_sorted:
            st.markdown(f"**File:** {r['filename']} | **Score:** {r['resume_score']} | **Eligible:** {r['eligible']}")

        # Score chart
        st.markdown("---")
        fig = px.bar(
            x=[r['filename'] for r in resumes_sorted],
            y=[r['resume_score'] for r in resumes_sorted],
            labels={"x": "Resume File", "y": "Score"},
            text=[r['resume_score'] for r in resumes_sorted],
            title="Resume Performance Over Time"
        )
        st.plotly_chart(fig, use_container_width=True)
