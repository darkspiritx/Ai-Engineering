# Day 5 – AI Resume Parser and Job Matching System

## Overview
Today I worked on an AI-powered resume screening system that analyzes a job description, extracts candidate information from resumes, and evaluates how well each candidate matches a job role.

## What I Learned
- Extracting structured information from job descriptions using an LLM.
- Creating Pydantic models for job descriptions and resumes.
- Generating JSON schemas from Pydantic models.
- Parsing PDF files using `pypdf`.
- Extracting text from DOCX files using `python-docx`.
- Using an LLM to convert resume text into structured candidate data.
- Comparing candidate profiles with job requirements.
- Generating candidate match scores and ranking candidates.

## Technologies Used
- Python
- Groq API
- Pydantic
- JSON
- `python-dotenv`
- `pypdf`
- `python-docx`

## Project Workflow

1. **Job Description Analysis:** Extract role, skills, education requirements, and responsibilities.
2. **Resume Reading:** Read candidate resumes in PDF and DOCX formats.
3. **Resume Parsing:** Use an LLM to extract candidate details into structured data.
4. **Job Matching:** Compare the parsed resume with the job requirements.
5. **Candidate Scoring:** Generate a match score and supporting details.
6. **Candidate Ranking:** Sort candidates and display the highest and lowest scoring profiles.

## Run the Script

Install dependencies:

```bash
uv add groq pydantic python-dotenv pypdf python-docx
```

Set your Groq API key in a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

Run:

```bash
uv run python resume_parser.py
```

## Important Notes
- The current example uses a sample Amazon SDE-I job description.
- Resume matching scores are LLM-generated estimates, not objective hiring decisions.
- Validate results before using them in real recruitment.
- Use dummy or anonymized resumes for public demonstrations. Do not upload other people's personal resumes without their explicit permission.
- Keep API keys and private candidate data out of GitHub.

## Learning Outcome
I combined LLM prompting, Pydantic validation, document processing, and structured data extraction in a practical AI application.
