# Day 3 – Understanding LLM Tokens

## Overview
Today I explored token usage in Large Language Models and learned how to inspect token consumption from an API response.

## What I Learned
- What tokens are in LLMs.
- Difference between prompt tokens and completion tokens.
- How to access token usage information from an API response.
- How to use the `max_tokens` parameter.
- What the finish reason indicates.

## Technologies Used
- Python
- Groq API
- `groq`
- `python-dotenv`

## Implementation
The `tokens.py` script contains multiple sample prompts and makes a chat completion request with a token limit.

It accesses:
- `prompt_tokens`
- `completion_tokens`
- `total_tokens`
- `finish_reason`

## Run the Script

```bash
uv add groq python-dotenv
uv run python tokens.py
```

## Key Concepts

| Term | Meaning |
|---|---|
| Prompt Tokens | Tokens used by the input |
| Completion Tokens | Tokens generated in the response |
| Total Tokens | Total token usage |
| Max Tokens | Limit on generated output tokens |

## Learning Outcome
I learned how to inspect token usage and understand why token limits matter when building LLM-powered applications.

**Note:** The current script constructs the message inside a loop but makes the API request after the loop. Therefore, it currently sends only the last prompt. The next improvement is to move the API call inside the loop to process every prompt.
