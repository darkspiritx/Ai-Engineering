# Day 8 – Prompt Chaining

## Overview

Day 8 of my AI Engineering journey focuses on **Prompt Chaining**, a technique used to build structured workflows by connecting multiple prompts.

Instead of solving a complex task with a single prompt, Prompt Chaining breaks it into smaller steps. The output of one prompt becomes the input for the next prompt.

## What I Learned

- Understanding Prompt Chaining.
- Breaking complex tasks into smaller steps.
- Connecting multiple prompts in a sequence.
- Passing the output of one LLM call to another.
- Building structured, multi-step AI workflows.
- Understanding how prompt chaining improves workflow organization.

## How Prompt Chaining Works

1. **Input:** Provide the initial input.
2. **First Prompt:** Process the input using an LLM.
3. **Output:** Capture the response from the first prompt.
4. **Second Prompt:** Pass the previous output into another prompt.
5. **Final Output:** Generate the final result after completing the chain.

## Example Workflow

```text
User Input
    |
    v
Prompt 1: Extract Key Information
    |
    v
Prompt 2: Analyze Information
    |
    v
Prompt 3: Generate Final Response
    |
    v
Final Output
```

## Key Takeaway

Prompt Chaining helps developers create complex AI applications through smaller, connected LLM tasks. It makes workflows more structured, modular, and easier to maintain.

## Technologies

- Python
- Groq API
- Large Language Models (LLMs)
- Prompt Engineering

## Learning Goals

- Build multi-step LLM applications.
- Understand sequential prompt execution.
- Create reusable prompt workflows.
- Explore advanced AI Engineering concepts.

---

**Part of my AI Engineering Learning Journey – Day 8.**descriptions and evaluates candidate-job compatibility.

*Note: The current resume and job description are sample data. Use anonymized or dummy candidate information in public repositories.*
