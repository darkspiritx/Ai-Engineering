# Day 4 – Structured Output with Pydantic

## Overview
Today I explored how to get structured JSON responses from an LLM and validate the extracted information using Pydantic.

## What I Learned
- What structured output means.
- How to define data models using Pydantic.
- How to generate JSON schemas with `model_json_schema()`.
- How to request JSON-formatted responses from an LLM.
- How to parse JSON using Python's `json` module.
- How to validate extracted data using a Pydantic model.

## Technologies Used
- Python
- Groq API
- Pydantic
- JSON
- `python-dotenv`

## Implementation
The `json_pydantic.py` script demonstrates a customer support ticket extraction example.

It:
1. Defines a `Ticket` model with name, email, issue, and mobile number fields.
2. Generates a JSON schema from the model.
3. Sends the schema and customer ticket text to the LLM.
4. Requests a JSON response.
5. Parses the response using `json.loads()`.
6. Validates the extracted data with `Ticket`.

## Run the Script

```bash
uv add groq pydantic python-dotenv
uv run python json_pydantic.py
```

## Key Concepts

- `BaseModel`: Defines the structure of data.
- `model_json_schema()`: Generates a JSON schema.
- `json.loads()`: Converts a JSON string into Python data.
- `Ticket(**data)`: Validates data against the Pydantic model.

## Learning Outcome
I learned how to move from unstructured LLM text responses toward structured and validated data.

**Note:** The current prompt uses `{text}` literally instead of inserting the `text` variable. This should be corrected using an f-string before relying on the example for accurate extraction.
