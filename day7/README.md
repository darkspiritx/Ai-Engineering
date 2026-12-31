# Day 7 – ReAct Agent with Tool Calling

## Overview
This project demonstrates a basic ReAct (Reasoning and Acting) agent using Groq LLM and Python. The agent can interact with external Python functions to retrieve product prices and perform calculations.

## Concepts Learned
- ReAct Agent Architecture
- Thought, Action, Observation, and Final Answer
- LLM Integration using Groq
- Python Function-based Tools
- Tool Execution
- Agent Loop and Message History

## Tools Implemented
- `get_product_price()` – Retrieves demo product prices.
- `calculator()` – Performs mathematical calculations.

## Technologies
- Python
- Groq API
- python-dotenv
- Regular Expressions

## Execution
```bash
uv sync
uv run python react_chain.py
```

## Environment Variable
Create a `.env` file and add:

```env
GROQ_API_KEY=your_groq_api_key
```

## Learning Outcome
Learned how an LLM-based agent decides which tool to call, executes the tool, receives observations, and continues until it generates a final response.

*Note: This is a learning project. Tool execution and input validation should be improved before production use.*