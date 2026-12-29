# Day 6 – Prompt Engineering with Groq API

## Overview

On Day 6 of my AI Engineering learning journey, I explored Prompt Engineering and learned how to interact with a Large Language Model (LLM) using the Groq API.

I built a simple customer complaint classification program that uses a structured prompt to classify user complaints into predefined categories.

## What I Learned

- Connecting Python applications with the Groq API.
- Initializing the Groq client.
- Loading API keys securely using environment variables.
- Creating reusable functions for LLM responses.
- Structuring prompts with clear instructions.
- Using role, task, constraints, output format, examples, and fallback instructions.
- Performing text classification using an LLM.

## Practical Implementation

### Customer Complaint Classification

The application acts as a customer support assistant for a mobile/laptop company.

It classifies customer complaints into four categories:

- **Billing:** Payment and invoice-related issues.
- **Technical:** Device or software-related problems.
- **Return:** Refund and product return requests.
- **Other:** Complaints unrelated to the above categories.

### Technologies Used

- Python
- Groq API
- LLM – OpenAI GPT-OSS 120B (through Groq)
- python-dotenv

## Project Structure

```text
day6/
├── src/
│   └── day6/
│       └── __init__.py
├── prompt_eng.py
├── pyproject.toml
└── README.md
```

## Setup Instructions

### 1. Install Dependencies

```bash
uv add groq python-dotenv
```

### 2. Configure Environment Variables

Create a `.env` file inside the `day6` directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual API key to GitHub.

### 3. Run the Application

```bash
uv run python prompt_eng.py
```

## Key Learning Outcome

This practice helped me understand how structured prompts guide LLM responses and how Python applications can communicate with an LLM through an API.

## Learning Status

- [x] Groq API integration
- [x] Environment variable handling
- [x] LLM response function
- [x] Structured prompt creation
- [x] Customer complaint classification example

---

**Part of my ongoing AI Engineering learning journey.**
