import streamlit as st
import pandas as pd
import PyPDF2
import docx

from src.text_preprocessing import preprocess_text
from src.skill_extractor import extract_skills
from src.similarity import calculate_similarity

from auth import register_user, login_user

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="AI Resume Screener", layout="wide")

# ---------- SESSION ----------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# ---------- AUTH PAGE ----------
def auth_page():
    st.title("🔐 Login / Signup")

    choice = st.radio("Select Option", ["Login", "Signup"])

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if choice == "Signup":
        if st.button("Create Account"):
            if register_user(username, password):
                st.success("✅ Account created successfully!")
            else:
                st.error("❌ Username already exists")

    elif choice == "Login":
        if st.button("Login"):
            if login_user(username, password):
                st.session_state.logged_in = True
                st.success("✅ Login successful!")
                st.rerun()
            else:
                st.error("❌ Invalid credentials")


# ---------- EXTRACT TEXT ----------
def extract_text(file):
    text = ""

    if file.name.endswith(".pdf"):
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text += content

    elif file.name.endswith(".docx"):
        doc = docx.Document(file)
        for para in doc.paragraphs:
            text += para.text + " "

    return text


# ---------- MAIN APP ----------
def main_app():

    st.title("🚀 AI Resume Screening Dashboard")

    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.rerun()

    # ---------- INPUT ----------
    job_desc = st.text_area("📌 Enter Job Description")

    uploaded_files = st.file_uploader(
        "📂 Upload Resumes (PDF/DOCX)",
        type=["pdf", "docx"],
        accept_multiple_files=True
    )

    if st.button("🔍 Analyze Resumes"):

        if not job_desc:
            st.warning("⚠ Please enter job description")
            return

        if not uploaded_files:
            st.warning("⚠ Please upload resumes")
            return

        results = []

        # ---------- PROCESS ----------
        for file in uploaded_files:
            raw_text = extract_text(file)

            processed_text = preprocess_text(raw_text)

            skills = extract_skills(raw_text)

            score = calculate_similarity(job_desc, processed_text)

            results.append({
                "name": file.name,
                "score": score,
                "skills": skills
            })

        # ---------- SORT ----------
        results = sorted(results, key=lambda x: x["score"], reverse=True)

        # ---------- GRAPH ----------
        st.subheader("📊 Candidate Ranking")
        df = pd.DataFrame(results)
        st.bar_chart(df.set_index("name")["score"])

        # ---------- RESULTS ----------
        st.subheader("📋 Detailed Results")

        for res in results:
            st.markdown("---")
            st.markdown(f"## 📄 {res['name']}")
            st.markdown(f"### 🎯 Match Score: **{res['score']}%**")

            # ---------- SKILLS ----------
            st.markdown("### 📌 Extracted Skills")
            if res["skills"]:
                st.info(", ".join(res["skills"]))
            else:
                st.warning("No skills detected")


# ---------- ROUTER ----------
if not st.session_state.logged_in:
    auth_page()
else:
    main_app()