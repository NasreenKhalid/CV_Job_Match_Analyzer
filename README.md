# 🎯 CV-to-Job Match Analyzer

A web app that compares your CV against a job description and tells you exactly what to fix before you apply — powered by an LLM.

## What it does

Paste your CV and a job description, and it returns:
- **A match score (0-100)**
- **Missing keywords/skills** — specific gaps between what the job asks for and what your CV shows
- **Concrete suggestions** — ready-to-adapt lines to add or reword, not generic advice

Built because I was tired of guessing what to tailor for each application — I now use it myself before every job application.

## Tech stack

- **Python** — core logic
- **Streamlit** — web interface
- **Groq API** (LLM inference) — analyzes the CV/job description match
- **python-dotenv** — environment variable management

## Setup

1. Clone this repo:
   ```bash
   git clone <your-repo-url>
   cd cv_job_matcher
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Get a free API key from [Groq Console](https://console.groq.com)

4. Create a `.env` file in the project root:
   ```
   GROQ_API_KEY=your_key_here
   ```

5. Run the app:
   ```bash
   streamlit run app.py
   ```

6. Open `http://localhost:8501` in your browser

## Screenshot

*(Add a screenshot of the app here once deployed — drag an image into this README on GitHub and it'll embed automatically)*

## Live demo

*(Add your Streamlit Community Cloud link here once deployed)*

## Why I built this

As part of my transition into Data Analytics, I wanted hands-on experience integrating LLM APIs into a practical tool — not just a proof-of-concept, but something genuinely useful in my own job search. This project covers prompt design, API integration, and building a usable interface end-to-end.

## Author

**Nasreen Khalid** — Data Analyst | Riyadh, Saudi Arabia
[LinkedIn](#) · [GitHub](#)