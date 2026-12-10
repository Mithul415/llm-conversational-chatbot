
# LLM Conversational Chatbot

A conversational AI chatbot built using Python, FastAPI, and Google's Gemini API. It supports multi-turn conversations by maintaining conversation history and provides a simple web-based chat interface.

## Features

- Integration with Google's Gemini LLM API.
- Multi-turn conversational support.
- Separate conversations using unique conversation IDs.
- Context window management (last 10 messages).
- Custom system prompt to control chatbot behaviour.
- API error handling and request timeout.
- Secure API key management using environment variables.
- Simple web interface built with HTML, CSS, and JavaScript.

## Tech Stack

- Python
- FastAPI
- Google Gemini API
- HTML
- CSS
- JavaScript

## Project Structure

```text
llm-conversational-chatbot/
├── main.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
├── static/
│   └── style.css
└── templates/
    └── index.html
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Mithul415/llm-conversational-chatbot.git
cd llm-conversational-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

Windows:
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 5. Run the application

```bash
uvicorn main:app --reload
```

### 6. Open the chatbot

Visit:

http://127.0.0.1:8000/

## API Endpoint

### POST /chat

Request:

```json
{
  "conversation_id": "chat_001",
  "message": "Hello!"
}
```

Response:

```json
{
  "conversation_id": "chat_001",
  "reply": "Hello! How can I help you?"
}
```

## How It Works

1. The user sends a message through the web interface.
2. JavaScript sends a POST request to the FastAPI backend.
3. FastAPI retrieves the conversation history using the conversation ID.
4. The message history and current message are sent to Gemini.
5. Gemini generates a response.
6. The conversation is updated and the response is returned to the frontend.

## Note

Conversation history is stored in memory and is cleared when the backend restarts. The application uses a Gemini API key supplied through an environment variable.
