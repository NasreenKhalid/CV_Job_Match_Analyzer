"""
CV-to-Job Match Analyzer — Web Interface (Streamlit)
------------------------------------------------------
Same logic as the terminal version, wrapped in a simple web UI.

Setup (if you haven't already):
  1. pip install streamlit groq python-dotenv
  2. Make sure your .env file has: GROQ_API_KEY=your_key_here

Run it with:
  streamlit run app.py

This opens a local web page at http://localhost:8501
"""

import os
import re
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

MODEL = "openai/gpt-oss-120b"  # current recommended Groq model (llama-3.3-70b-versatile was deprecated June 2026)

# ---- Page setup ----
st.set_page_config(page_title="CV-Job Match Analyzer", page_icon="🎯", layout="centered")

# ---- Custom styling ----
st.markdown("""
<style>
    /* Hide default Streamlit branding (menu, footer, "made with Streamlit" badge) */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    div[data-testid="stToolbar"] {visibility: hidden;}
    div[data-testid="stDecoration"] {visibility: hidden;}
    a[href*="streamlit.io"] {display: none !important;}

    /* Overall page background - light, airy gradient */
    .stApp {
        background: linear-gradient(180deg, #fbfaf6 0%, #f2f1e8 100%);
    }

    /* Header block */
    .app-header {
        text-align: center;
        padding: 1.5rem 0 0.5rem 0;
    }
    .app-header h1 {
        font-size: 2.2rem;
        font-weight: 700;
        color: #5C6B4A;
        margin-bottom: 0.3rem;
    }
    .app-header p {
        color: #6b6f61;
        font-size: 1.02rem;
        margin-top: 0;
    }

    /* Text areas */
    .stTextArea textarea {
        border-radius: 10px;
        border: 1px solid #d9d6c8;
        font-size: 0.92rem;
    }

    /* Analyze button */
    div.stButton > button {
        background: #556B2F;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 1.4rem;
        font-weight: 600;
        font-size: 1rem;
        width: 100%;
        transition: opacity 0.2s ease;
    }
    div.stButton > button:hover {
        opacity: 0.88;
        color: white;
    }

    /* Result card */
    .result-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem 1.8rem;
        margin-top: 1.2rem;
        box-shadow: 0 2px 12px rgba(85, 107, 47, 0.1);
        border: 1px solid #e5e3d6;
    }

    /* Score badge */
    .score-badge {
        display: inline-block;
        background: #556B2F;
        color: white;
        font-size: 1.4rem;
        font-weight: 700;
        padding: 0.5rem 1.2rem;
        border-radius: 50px;
        margin-bottom: 0.8rem;
    }

    /* Footer */
    .app-footer {
        text-align: center;
        color: #9aa0ab;
        font-size: 0.85rem;
        padding: 2.5rem 0 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# ---- Header ----
st.markdown("""
<div class="app-header">
    <h1>🎯 CV-to-Job Match Analyzer</h1>
    <p>Paste your CV and a job description to see how well they match — and exactly what to fix before you apply.</p>
</div>
""", unsafe_allow_html=True)


def build_prompt(cv_text: str, job_description: str) -> str:
    return f"""You are an experienced technical recruiter reviewing a candidate's CV against a specific job description.

JOB DESCRIPTION:
{job_description}

CANDIDATE CV:
{cv_text}

Do the following, and ONLY the following, in this exact format:

MATCH SCORE: <a number from 0-100 representing how well this CV matches this job description>

MISSING KEYWORDS/SKILLS: <a bullet list of up to 5 specific skills, tools, or keywords the job description asks for that are NOT clearly present in the CV. Be specific — name the actual skill, not a vague category.>

SUGGESTIONS: <2-3 concrete, specific lines the candidate could add or reword in their CV to close the gap. These should be ready to adapt, not generic advice like "highlight your skills more".>

Be honest and specific. Do not inflate the score to be encouraging — the candidate needs accurate feedback, not a pep talk."""


def extract_score(result_text: str):
    """Pull the numeric match score out of the LLM's response. Returns None if not found."""
    match = re.search(r"MATCH SCORE:\s*(\d{1,3})", result_text)
    if match:
        return min(int(match.group(1)), 100)
    return None


def analyze_match(cv_text: str, job_description: str) -> str:
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        st.error("GROQ_API_KEY not found. Check your .env file.")
        st.stop()

    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": build_prompt(cv_text, job_description)}],
        temperature=0.3,
        max_tokens=600,
    )
    return response.choices[0].message.content


# ---- Input fields ----
col1, col2 = st.columns(2)
with col1:
    cv_text = st.text_area("📄 Your CV", height=300, placeholder="Paste your CV text here...")
with col2:
    job_description = st.text_area("💼 Job Description", height=300, placeholder="Paste the job description here...")

# ---- Analyze button ----
if st.button("Analyze Match", type="primary"):
    if not cv_text.strip() or not job_description.strip():
        st.warning("Please paste both your CV and the job description.")
    else:
        with st.spinner("Analyzing..."):
            result = analyze_match(cv_text, job_description)

        score = extract_score(result)
        if score is not None:
            st.markdown(f'<div class="score-badge">Match Score: {score}/100</div>', unsafe_allow_html=True)
            st.progress(score / 100)

        st.markdown(f'<div class="result-card">{result}</div>', unsafe_allow_html=True)

# ---- Footer ----
st.markdown("""
<div class="app-footer">
    Made by Nasreen Khalid 2026
</div>
""", unsafe_allow_html=True)