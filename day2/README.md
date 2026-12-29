# Day 2 – System and User Messages

## Overview
Today I explored how messages are structured when interacting with an LLM through the Groq API.

## What I Learned
- The difference between system and user messages.
- How message roles provide context to an LLM.
- How to pass prompts to a chat completion API.
- Introduction to the temperature parameter.
- How temperature can influence the variation and creativity of model responses.

## Technologies Used
- Python
- Groq API
- `groq`
- `python-dotenv`

## Implementation
The `sys_temp.py` script:
1. Loads the Groq API key.
2. Initializes the Groq client.
3. Defines a user prompt.
4. Sends a chat completion request with a temperature setting.
5. Prints the generated response.

## Run the Script

```bash
uv add groq python-dotenv
uv run python sys_temp.py
```

## Key Concept

- **System message:** Provides instructions or context to the model.
- **User message:** Contains the user's actual request.
- **Temperature:** Controls response randomness; lower values generally produce more predictable outputs.

**Learning Note:** The current script defines a system message but does not include it in the messages sent to the API. This is something to improve in the next revision.
