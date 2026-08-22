import json
import os
import re
from groq import Groq

MODEL = "openai/gpt-oss-120b"


def _client():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not set.")

    return Groq(api_key=api_key)


def _chat(system_prompt: str, user_prompt: str) -> str:
    response = _client().chat.completions.create(
        model=MODEL,
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            },
        ],
    )

    return response.choices[0].message.content


def _extract_json(text: str):
    text = text.strip()

    text = re.sub(
        r"^```(?:json)?\s*",
        "",
        text,
        flags=re.I
    )

    text = re.sub(
        r"\s*```$",
        "",
        text
    )

    try:
        return json.loads(text)

    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")

        if start == -1 or end == -1:
            raise ValueError(
                "The AI did not return valid JSON."
            )

        return json.loads(text[start:end + 1])


def analyze_resume(resume: str, job_description: str) -> dict:

    system = """
You are an expert ATS resume evaluator and technical recruiter.

Compare a resume with a job description.

Return ONLY valid JSON.

Do not invent experience, education, projects,
skills or qualifications that are not present
in the resume.
"""

    user = f"""
Analyze the following resume against the job description.

RESUME:
{resume[:18000]}

JOB DESCRIPTION:
{job_description[:18000]}

Return exactly this JSON structure:

{{
  "match_score": 0,
  "matching_skills": [],
  "missing_skills": [],
  "ats_keywords": [],
  "experience_match": "",
  "recommendation": "",
  "detailed_analysis": ""
}}

Rules:

- match_score must be an integer from 0 to 100.
- matching_skills must contain skills supported by the resume.
- missing_skills must contain important JD skills not demonstrated.
- ats_keywords should contain important keywords from the JD.
- experience_match should compare candidate experience with the role.
- recommendation should give practical advice.
"""

    return _extract_json(
        _chat(system, user)
    )


def improve_resume_summary(resume: str) -> str:

    system = """
You are a professional technical resume writer.

Create concise, ATS-friendly content.

Never invent qualifications.
"""

    user = f"""
Rewrite the professional summary of this resume
for a software/AI job.

Use only information supported by the resume.

RESUME:
{resume[:12000]}

Return only the improved
3-5 sentence professional summary.
"""

    return _chat(system, user)


def generate_interview_questions(
    resume: str,
    job_description: str
) -> list:

    system = """
You generate realistic technical interview questions.

Return ONLY valid JSON.
"""

    user = f"""
Create 10 interview questions based on this resume
and job description.

RESUME:
{resume[:12000]}

JOB DESCRIPTION:
{job_description[:12000]}

Return:

{{
    "questions": [
        "question 1",
        "question 2"
    ]
}}
"""

    data = _extract_json(
        _chat(system, user)
    )

    questions = data.get("questions", [])

    return questions if isinstance(questions, list) else []