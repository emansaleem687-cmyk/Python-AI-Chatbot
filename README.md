# Python AI Chatbot

A simple command-line chatbot built with Python. It uses the Groq API through the OpenAI Python library and remembers the conversation, so follow-up questions work.

## Features
- Chat with an AI model from your terminal
- Use a browser-based chat interface
- Remembers earlier messages in the conversation
- Customizable personality through the system message
- Type `quit` to exit

## Tech used
- Python 3.11
- OpenAI Python library (pointed at Groq's API)
- Model: `openai/gpt-oss-20b`

## Setup

1. Clone the repo:
   ```
   git clone https://github.com/YOUR-USERNAME/chatbot.git
   cd chatbot
   ```

2. Create and activate a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install dependencies:
   ```
   python -m pip install -r requirements.txt
   ```

4. Get a free API key from [console.groq.com/keys](https://console.groq.com/keys) and set it (PowerShell):
   ```
   $env:GROQ_API_KEY="your-key-here"
   ```

5. Run the chatbot:
   ```
   python chatbot.py
   ```
   Or start the web interface:
   ```
   python app.py
   ```
   Then open `http://127.0.0.1:5000`.

## Example
```
You: Hi, how are you?
Bot: I'm doing well, thanks for asking! How can I help you today?
```

## Customize
Change the `system` message in `chatbot.py` to give the bot a different role, such as a study helper or a tutor for a subject you're learning.

## Note
Never upload your API key to GitHub. This project reads it from an environment variable, so the key stays out of the code.

## Ideas for future improvements
- Stream replies word by word
- Save chat history to a file

## Author
Eman Saleem
