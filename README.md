# Python AI Chatbot

A conversational AI chatbot with a command-line interface and a Flask web interface, powered by large language models served through the Groq API.

## Overview

The project sends user messages to an LLM through Groq's OpenAI-compatible endpoint and keeps the full conversation history so the model can handle follow-up questions. It is built to be simple, readable, and easy to extend.

## Demo

<p align="center">
<img width="952" height="872" alt="Screenshot 2026-12-22 132506" src="https://github.com/user-attachments/assets/d907bdff-a977-49b0-9f4d-38fe4be419d5" />

<p align="center">
<img width="916" height="817" alt="Screenshot 2026-12-22 133431" src="https://github.com/user-attachments/assets/15b406b9-c7b6-4a56-876e-78254fc27b8f" />


## Features

- Dual interfaces: terminal chat and browser-based chat
- Multi-turn conversation memory
- Configurable system prompt for custom personas and use cases
- Graceful handling of API and network errors
- Secrets loaded from environment variables, never from source code

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11 |
| Web framework | Flask |
| LLM access | Groq API via the OpenAI Python SDK |
| Model | `openai/gpt-oss-20b` |

## Project Structure

```
Python-AI-Chatbot/
├── app.py              # Flask web application
├── chatbot.py          # Command-line chatbot
├── templates/          # HTML templates
├── static/             # Front-end assets
├── requirements.txt
└── README.md
```

## Quick Start

```bash
git clone https://github.com/emansaleem687-cmyk/Python-AI-Chatbot.git
cd Python-AI-Chatbot

python -m venv .venv
# Windows:      .venv\Scripts\Activate.ps1
# macOS/Linux:  source .venv/bin/activate

pip install -r requirements.txt
```

Set your Groq API key ([get one here](https://console.groq.com/keys)):

```bash
# Windows (PowerShell)
$env:GROQ_API_KEY="your-key"

# macOS / Linux
export GROQ_API_KEY="your-key"
```

Run the app:

```bash
python chatbot.py   # CLI
python app.py       # Web UI at http://127.0.0.1:5000
```

## Configuration

| Setting | Location | Description |
|---|---|---|
| `GROQ_API_KEY` | Environment variable | Groq API key (required) |
| Model name | `chatbot.py`, `app.py` | Any chat model available on Groq |
| System prompt | `chatbot.py`, `app.py` | Controls the assistant's behavior and tone |

## Security

API keys are read from the environment and are never committed to the repository. If a key is exposed, revoke it in the Groq console and generate a new one.

## Roadmap

- [ ] Streaming responses
- [ ] Persistent chat history
- [ ] Document-based question answering
- [ ] Cloud deployment

## Author

**Eman Saleem**
[GitHub](https://github.com/emansaleem687-cmyk)
