# Day 8 – AI Resume and Job Description Matcher

## Overview
This project uses a Large Language Model (LLM) to analyze a candidate's resume and compare the extracted skills with the requirements of a Job Description (JD).

## Workflow
1. Extract skills from the candidate resume.
2. Extract required skills from the Job Description.
3. Compare both skill sets using an LLM.
4. Generate a candidate matching score and evaluation.

## Concepts Learned
- Prompt Engineering
- LLM-based Information Extraction
- Resume Skill Extraction
- Job Description Analysis
- Skill Matching
- Multi-step LLM Workflows

## Technologies
- Python
- Groq API
- python-dotenv

## Execution
```bash
uv sync
uv run python chain.py
```

## Environment Variable
Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

## Learning Outcome
Learned how to build a multi-step AI workflow that extracts information from resumes and job descriptions and evaluates candidate-job compatibility.

*Note: The current resume and job description are sample data. Use anonymized or dummy candidate information in public repositories.*