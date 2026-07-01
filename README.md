# 🤖 Autonomous AI Document Generation Agent

![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT-orange)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue)
![SQLAlchemy](https://img.shields.io/badge/ORM-SQLAlchemy-red)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

An autonomous AI agent built with **Python**, **FastAPI**, **OpenAI**,
**SQLite**, and **SQLAlchemy** that understands natural language
requests, autonomously plans its own tasks, executes them, reflects on
the generated content, maintains conversation memory, and produces
professional Microsoft Word (`.docx`) documents.

------------------------------------------------------------------------

# 🌟 Project Highlights

- 🧠 Autonomous AI agent capable of planning and executing tasks without predefined workflows.
- 📋 Dynamically generates an execution plan (TODO list) from natural language requests.
- 🔄 Performs reflection and self-review to improve document quality.
- 💾 Maintains session-based conversation memory using SQLite.
- 🛠️ Uses a modular tool-calling architecture for extensibility.
- 📄 Generates professional Microsoft Word (.docx) documents.
- ⚡ Built with a clean, production-inspired architecture using FastAPI and SQLAlchemy.

------------------------------------------------------------------------

# 🏛️ Architecture Decisions

| Decision | Reason |
|----------|--------|
| Modular Agent Architecture | Keeps planning, execution, reflection, and tools independent. |
| SQLite Conversation Memory | Enables session persistence without external infrastructure. |
| SQLAlchemy ORM | Simplifies database interactions and improves maintainability. |
| Tool Dispatcher | Makes it easy to plug in new tools without modifying the executor. |
| Reflection Agent | Improves output quality before document generation. |
| OpenAI Provider Abstraction | Makes switching to other LLM providers straightforward. |

------------------------------------------------------------------------

# 🏗️ Architecture

``` text
Client
   │
POST /agent
   │
   ▼
Agent Controller
   │
   ├── Load Conversation Memory (SQLite)
   ├── Planner
   ├── Executor
   ├── Document Composer
   ├── Reflection Agent
   ├── DOCX Generator
   └── Save Conversation Memory
```

------------------------------------------------------------------------

# 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| **Programming Language** | Python 3.13 |
| **API Framework** | FastAPI |
| **LLM Provider** | OpenAI |
| **Database** | SQLite |
| **ORM** | SQLAlchemy |
| **Document Generation** | python-docx |
| **Data Validation** | Pydantic |
| **ASGI Server** | Uvicorn |

------------------------------------------------------------------------

# 📂 Project Structure

``` text
app/
├── agent/
├── api/
├── database/
├── llm/
├── memory/
├── models/
├── prompts/
├── tools/
├── utils/
├── config.py
└── main.py
```

------------------------------------------------------------------------

# 🚀 Installation

``` bash
git clone <repository-url>
cd <repository-folder>

python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

------------------------------------------------------------------------

# 🔑 Environment Variables

Create a `.env` file.

``` env
OPENAI_API_KEY=your_openai_api_key
MODEL_NAME=gpt-4.1-mini
```

------------------------------------------------------------------------

# ▶️ Run

``` bash
uvicorn app.main:app --reload
```

Swagger:

    http://127.0.0.1:8000/docs

------------------------------------------------------------------------

# 📡 API

## POST /agent

### New Conversation

``` json
{
  "request": "Create a proposal for implementing an AI-powered customer support platform."
}
```

Response returns an auto-generated `session_id`.

### Continue Existing Conversation

``` json
{
  "session_id": "project-alpha",
  "request": "Add a project timeline and estimated budget."
}
```

### Another Follow-up

``` json
{
  "session_id": "project-alpha",
  "request": "Include project risks and success metrics."
}
```

The same `session_id` loads previous conversation history from SQLite
before planning.

------------------------------------------------------------------------

# 💾 Conversation Memory

Two-table schema:

## conversation_sessions

  Column
  ------------
  id
  session_id
  created_at
  updated_at

## conversation_messages

  Column
  --------------
  id
  session_id
  role
  message_type
  content
  created_at

Each session can contain multiple user and assistant interactions.

------------------------------------------------------------------------

# 📸 Screenshots

## Swagger API

Shows the FastAPI interactive documentation used to test the agent.

![Swagger UI Request](SwaggerUI1.png)



---

## Autonomous Agent Response

Example response returned by the `/agent` endpoint.

![Swagger UI Response](SwaggerUI2.png)

---

## Generated Microsoft Word Document

Example of a professionally formatted `.docx` document generated by the agent.

![Generated Docx](Docx1.png)

![Generated Docx](Docx2.png)


------------------------------------------------------------------------

# 🧠 Engineering Improvements

-   Autonomous planning
-   Reflection / self-check
-   Conversation memory
-   Tool calling
-   Modular architecture
-   Session-based context
-   DOCX generation

------------------------------------------------------------------------

# 📌 Example Use Cases

-   Business Proposal
-   Project Plan
-   Technical Design Document
-   Product Requirement Document
-   Meeting Minutes
-   Standard Operating Procedure (SOP)
-   Business Report

------------------------------------------------------------------------

# 👨‍💻 Author

**Jatin Rokde**

AI Engineer \| Python \| Generative AI \| Agentic AI

**LinkedIn**

https://www.linkedin.com/in/jatinrokde0917/

**GitHub**

https://github.com/JatinRokde



