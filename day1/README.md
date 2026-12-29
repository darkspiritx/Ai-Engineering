# Day 1 – First LLM API Call

## Overview
Today I started my AI Engineering journey by connecting a Python application with a Large Language Model (LLM) using the Groq API.

## What I Learned
- How to use the Groq Python SDK.
- How to load environment variables using `python-dotenv`.
- How to securely access an API key.
- How to create chat messages using `role` and `content`.
- How to send a request to an LLM and retrieve its response.

## Technologies Used
- Python
- Groq API
- `groq`
- `python-dotenv`

## Implementation
The `hello_llm.py` script:
1. Loads the API key from environment variables.
2. Initializes the Groq client.
3. Defines a model and user prompt.
4. Sends a chat completion request.
5. Extracts and prints the model response.

## Environment Setup
Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

Install dependencies:

```bash
uv add groq python-dotenv
```

Run:

```bash
uv run python hello_llm.py
```

**Note:** Never commit your `.env` file or expose your API key.
