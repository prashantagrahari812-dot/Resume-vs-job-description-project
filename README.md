# Resume vs Job Description Analyzer

A Streamlit + Groq Generative AI project that compares a PDF resume with a job description.

## Features

- PDF resume text extraction
- AI-powered resume/JD matching
- Match score
- Matching skills
- Missing skills
- ATS keywords
- Experience analysis
- Resume summary improvement
- AI-generated interview questions

## Setup

### 1. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Create `.env`

Copy `.env.example` to `.env` and add your Groq API key:

```env
GROQ_API_KEY=your_actual_key
GROQ_MODEL=llama-3.3-70b-versatile
```

Never upload `.env` or your API key to GitHub.

### 4. Run

```powershell
streamlit run app.py
```

## Project Flow

Resume PDF -> Text Extraction -> Groq LLM -> Resume/JD Analysis -> Results

## Future Improvements

- RAG-based job knowledge
- Vector database
- Multi-agent career assistant
- Resume section rewriting
- Job recommendation system
- OCR for scanned resumes
- Database for user history
