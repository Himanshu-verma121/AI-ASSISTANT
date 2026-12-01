# AI Personal Assistant

<p align="center">
  <strong>A lightweight web assistant for question answering and email summarization.</strong><br>
  Flask interface connected to a Groq-hosted language model.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-Web%20Framework-000000?logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/Groq-LLM%20API-F55036" alt="Groq">
  <img src="https://img.shields.io/badge/HTML%20%2F%20CSS-Web%20UI-E34F26" alt="HTML and CSS">
</p>

---

## Overview

AI Personal Assistant provides two focused AI utilities through a browser interface: general question answering and concise email summarization. The Flask server sends user input to a Groq chat completion endpoint and returns the generated response to the frontend.

## Features

- Ask questions through an interactive web form
- Summarize pasted email content into a short overview
- Asynchronous frontend requests with loading feedback
- JSON responses from Flask routes
- API key configuration through environment variables

## Workflow

```mermaid
flowchart LR
    A[User Input] --> B[Flask Route]
    B --> C[Groq Chat Completion]
    C --> D[Generated Answer or Summary]
    D --> E[Browser UI]
```

## Tech Stack

| Area | Technology |
|---|---|
| Backend | Flask |
| LLM client | OpenAI-compatible Python SDK |
| Model provider | Groq API |
| Frontend | HTML, CSS, JavaScript |
| Configuration | python-dotenv |

## Project Structure

```text
AI-ASSISTANT/
├── main.py
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Setup

```bash
git clone https://github.com/Himanshu-verma121/AI-ASSISTANT.git
cd AI-ASSISTANT

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
API_KEY_GROQ=your_groq_api_key
```

Run the application:

```bash
python main.py
```

Open [http://localhost:5000](http://localhost:5000).

## Routes

| Method | Route | Description |
|---|---|---|
| `GET` | `/` | Render the assistant interface |
| `POST` | `/ask` | Generate an answer to a question |
| `POST` | `/summarize` | Summarize pasted email text |

## Notes

- The model identifier is configured in `main.py`; use a model currently available to your Groq account.
- Submitted text is sent to the configured LLM provider for processing.
- Do not paste passwords, private credentials, or confidential email content into an unsecured deployment.
- Run with a production WSGI server and disable debug mode before deploying publicly.
