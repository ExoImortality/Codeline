"""
Open AI Chat API
-----------------
A free, open-source AI chat API powered by Ollama (https://ollama.com).

This runs an open-source language model (e.g. Llama 3, Mistral, Gemma)
locally on your own machine/server and exposes it as a simple REST API
you can call from anywhere.

Endpoints:
  GET  /          -> health check
  POST /chat      -> send a message, get an AI response

Requirements:
  1. Install Ollama: https://ollama.com/download
  2. Pull a model:    ollama pull llama3
  3. Run this API:    uvicorn main:app --reload
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests

app = FastAPI(
    title="Open AI Chat API",
    description="A free, open-source AI chat API powered by Ollama",
    version="1.0.0",
)

# Ollama runs locally by default on this address
OLLAMA_URL = "http://localhost:11434/api/generate"

# Default model. Change this to any model you've pulled with `ollama pull <model>`
DEFAULT_MODEL = "llama3"


class ChatRequest(BaseModel):
    message: str
    model: str = DEFAULT_MODEL


class ChatResponse(BaseModel):
    response: str
    model: str


@app.get("/")
def root():
    return {
        "status": "ok",
        "message": "AI API is running. POST a JSON body to /chat to talk to the model.",
        "example_body": {"message": "Hello, who are you?"},
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    payload = {
        "model": request.model,
        "prompt": request.message,
        "stream": False,
    }

    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=120)
        r.raise_for_status()
    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Could not connect to Ollama. Is it installed and running? "
                   "Start it with the 'ollama serve' command, or just open the Ollama app.",
        )
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Error contacting model: {e}")

    data = r.json()
    return ChatResponse(response=data.get("response", "").strip(), model=request.model)
