import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai
from google.genai import types
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request

load_dotenv()

client = genai.Client(
    http_options=types.HttpOptions(
        timeout=30000
    )
)
SYSTEM_PROMPT = """
You are a helpful and friendly AI assistant.
Give clear, accurate, and easy-to-understand answers.
Keep your responses concise unless more detail is needed.
"""
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request}
    )

conversations = {}

class ChatRequest(BaseModel):
    conversation_id: str
    message: str

@app.post("/chat")
def chat(request: ChatRequest):
    if request.conversation_id not in conversations:
        conversations[request.conversation_id] = []

    history = conversations[request.conversation_id]

    messages = history[-10:] + [
        {
            "role": "user",
            "parts": [{"text": request.message}]
        }
    ]
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=messages,
            config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT
            )
        )
        reply = response.text

        if not reply:
            raise ValueError("Empty response from Gemini")

        # Save user message and model response
        history.append({
            "role": "user",
            "parts": [{"text": request.message}]
        })

        history.append({
            "role": "model",
            "parts": [{"text": reply}]
        })

        history[:] = history[-10:]

        return {
            "conversation_id": request.conversation_id,
            "reply": reply
        }
    except Exception as e:
        print("Gemini API Error:", e)
        raise HTTPException(
            status_code=502,
            detail="AI service is temporarily unavailable."
        )