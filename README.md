# AI Engineering Journey 🚀

Welcome to my AI Engineering learning repository!

This repository documents my hands-on journey of learning AI Engineering with Python and Large Language Models (LLMs). It contains daily exercises, experiments, and practical projects built while exploring LLM APIs, prompt engineering, structured outputs, document processing, and AI agents.

The repository is organized by day. Each day's folder contains its source code, project dependencies, and a README with details about the concepts and implementation.

## 📚 Learning Progress

| Day | Project / Focus | Key Concepts |
|---|---|---|
| [Day 1](./day1/) | First LLM API Call | Groq API, Python SDK, environment variables, chat completions |
| [Day 2](./day2/) | System and User Messages | Message roles, prompt structure, temperature |
| [Day 3](./day3/) | Understanding LLM Tokens | Prompt tokens, completion tokens, total usage, token limits |
| [Day 4](./day4/) | Structured Output with Pydantic | JSON responses, Pydantic models, JSON Schema, data validation |
| [Day 5](./day5/) | AI Resume Parser and Job Matching | PDF/DOCX text extraction, structured resume parsing, skill matching, scoring and ranking |
| [Day 6](./day6/) | Prompt Engineering | Structured prompts, reusable LLM functions, customer complaint classification |
| [Day 7](./day7/) | ReAct Agent with Tool Calling | Thought–Action–Observation loop, Python tools, agent execution |
| [Day 8](./day8/) | AI Resume and Job Description Matcher | Skill extraction, JD analysis, LLM-based comparison, multi-step workflow |

## 🧠 Skills and Concepts

- **LLM Fundamentals:** Chat completion APIs, message roles, model parameters, and token usage.
- **Prompt Engineering:** Clear instructions, task definition, constraints, output formats, and classification prompts.
- **Structured Outputs:** JSON, JSON Schema, Pydantic models, and validation.
- **Document Processing:** Extracting text from PDF and DOCX resumes.
- **LLM-powered Applications:** Resume parsing, job-description analysis, skill matching, and candidate evaluation.
- **AI Agents:** ReAct pattern, tool selection, Python function execution, and observations.

## 🛠️ Technologies

- Python
- Groq API and Groq Python SDK
- Large Language Models (LLMs)
- Pydantic
- JSON
- python-dotenv
- pypdf
- python-docx
- Regular Expressions
- uv – Python package and project manager
- Git and GitHub

## 📁 Repository Structure

```text
Ai-Engineering/
│
├── day1/
│   ├── hello_llm.py
│   ├── pyproject.toml
│   └── README.md
│
├── day2/
│   ├── sys_temp.py
│   ├── pyproject.toml
│   └── README.md
│
├── day3/
│   ├── tokens.py
│   ├── pyproject.toml
│   └── README.md
│
├── day4/
│   ├── json_pydantic.py
│   ├── pyproject.toml
│   └── README.md
│
├── day5/
│   ├── resume_parser.py
│   ├── resumes/
│   ├── pyproject.toml
│   └── README.md
│
├── day6/
│   ├── prompt_eng.py
│   ├── pyproject.toml
│   └── README.md
│
├── day7/
│   ├── react_chain.py
│   ├── pyproject.toml
│   └── README.md
│
├── day8/
│   ├── chain.py
│   ├── pyproject.toml
│   └── README.md
│
└── README.md
```

Each day is maintained as an independent Python project with its own dependencies and setup.

## ⚙️ Getting Started

### 1. Prerequisites

Install:
- Python
- [uv](https://docs.astral.sh/uv/)
- A [Groq API key](https://console.groq.com/)

### 2. Clone the repository

```bash
git clone https://github.com/darkspiritx/Ai-Engineering.git
cd Ai-Engineering
```

### 3. Open a day's project

For example, to run Day 7:

```bash
cd day7
uv sync
```

### 4. Configure the API key

Create a `.env` file inside that day's folder (where the Python script loads environment variables):

```env
GROQ_API_KEY=your_groq_api_key
```

Use your own API key. Never commit `.env` files, API keys, or other secrets.

### 5. Run a script

For example:

```bash
uv run python react_chain.py
```

For other days, check that day's README for the correct script name and dependencies.

## 🔐 Privacy and Responsible Use

- Never upload API keys, passwords, or secret credentials.
- Use dummy or anonymized candidate data for resume-parsing demonstrations.
- Do not publish another person's resume or personal information without their explicit permission.
- Treat LLM-generated resume match scores as estimates, not as objective or final hiring decisions.
- Validate model outputs and tool inputs before using these examples in real applications.

## 🎯 Learning Goals

- Build a strong foundation in LLM application development.
- Become comfortable integrating LLM APIs with Python.
- Design clear and reliable prompts.
- Generate and validate structured model outputs.
- Build practical AI-powered workflows.
- Understand the fundamentals of tool-using agents.
- Improve projects incrementally through hands-on practice.

## 👨‍💻 Author

**Mohit Prajapati**

- GitHub: [@darkspiritx](https://github.com/darkspiritx)
- LinkedIn: [Mohit Prajapati](https://linkedin.com/in/mohitprajapati0929)

---

This repository is a work in progress and will continue to grow as I learn and build more AI Engineering projects.

⭐ If you find this learning journey useful, feel free to explore the daily folders and their individual README files.
