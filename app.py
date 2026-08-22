import os
import streamlit as st
from dotenv import load_dotenv
from pdf_parser import extract_text_from_pdf
from groq_helper import (
    analyze_resume,
    improve_resume_summary,
    generate_interview_questions,
)

load_dotenv()

st.set_page_config(
    page_title="Resume vs Job Description AI",
    page_icon="📄",
    layout="wide",
)

st.title("📄 Resume vs Job Description Analyzer")
st.caption("Generative AI-powered resume matching and career analysis")

if not os.getenv("GROQ_API_KEY"):
    st.error("GROQ_API_KEY is missing. Add it to your .env file.")
    st.stop()

resume_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
job_description = st.text_area(
    "Paste the Job Description",
    height=280,
    placeholder="Paste the complete job description here...",
)

if resume_file:
    try:
        resume_text = extract_text_from_pdf(resume_file)
        with st.expander("View extracted resume text"):
            st.text(resume_text[:12000])
    except Exception as e:
        st.error(f"Could not read the PDF: {e}")
        resume_text = ""
else:
    resume_text = ""

if st.button("🚀 Analyze Resume", type="primary", use_container_width=True):
    if not resume_text.strip():
        st.warning("Please upload a readable PDF resume.")
    elif not job_description.strip():
        st.warning("Please enter the job description.")
    else:
        with st.spinner("Analyzing resume with Groq AI..."):
            try:
                result = analyze_resume(resume_text, job_description)
                st.session_state["analysis"] = result
                st.session_state["resume_text"] = resume_text
            except Exception as e:
                st.error(f"Analysis failed: {e}")

analysis = st.session_state.get("analysis")

if analysis:
    st.divider()
    st.header("📊 Analysis Result")

    score = analysis.get("match_score", 0)
    try:
        score = int(score)
    except (TypeError, ValueError):
        score = 0
    score = max(0, min(100, score))

    col1, col2, col3 = st.columns(3)
    col1.metric("Overall Match", f"{score}%")
    col2.metric("Matched Skills", len(analysis.get("matching_skills", [])))
    col3.metric("Missing Skills", len(analysis.get("missing_skills", [])))

    st.progress(score / 100)

    left, right = st.columns(2)

    with left:
        st.subheader("✅ Matching Skills")
        for skill in analysis.get("matching_skills", []):
            st.write(f"• {skill}")

        st.subheader("⚠️ Missing Skills")
        for skill in analysis.get("missing_skills", []):
            st.write(f"• {skill}")

    with right:
        st.subheader("📌 ATS Keywords")
        keywords = analysis.get("ats_keywords", [])
        st.write(", ".join(keywords) if keywords else "No keywords returned.")

        st.subheader("🎯 Experience Match")
        st.write(analysis.get("experience_match", "Not available"))

        st.subheader("💡 Recommendation")
        st.write(analysis.get("recommendation", "Not available"))

    st.subheader("🧠 Detailed Analysis")
    st.write(analysis.get("detailed_analysis", "Not available"))

    if st.button("✨ Improve My Resume Summary"):
        with st.spinner("Generating improved summary..."):
            try:
                summary = improve_resume_summary(st.session_state["resume_text"])
                st.subheader("Improved Resume Summary")
                st.write(summary)
            except Exception as e:
                st.error(f"Could not generate summary: {e}")

    if st.button("🎤 Generate Interview Questions"):
        with st.spinner("Generating interview questions..."):
            try:
                questions = generate_interview_questions(
                    st.session_state["resume_text"],
                    job_description,
                )
                st.subheader("Interview Questions")
                for i, q in enumerate(questions, 1):
                    st.write(f"**{i}.** {q}")
            except Exception as e:
                st.error(f"Could not generate questions: {e}")
