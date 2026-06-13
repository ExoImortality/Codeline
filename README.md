# Open AI Chat API

A free, open-source AI chat API written in Python (FastAPI), powered by
[Ollama](https://ollama.com) — runs real open-source language models
(Llama 3, Mistral, Gemma, etc.) on your own computer or server, with
no API keys and no cost.

## How it works

```
You -> POST /chat -> FastAPI server -> Ollama (local AI model) -> response back to you
```

## Setup

1. **Install Ollama** (one-time): https://ollama.com/download
   Available for Windows, Mac, and Linux.

2. **Download a free AI model** (run in your terminal):
   ```bash
   ollama pull llama3
   ```
   You can swap `llama3` for any other model name from
   https://ollama.com/library (e.g. `mistral`, `gemma`).

3. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API**:
   ```bash
   uvicorn main:app --reload
   ```
   It will start at `http://127.0.0.1:8000`

5. **Test it**:
   ```bash
   curl -X POST http://127.0.0.1:8000/chat \
        -H "Content-Type: application/json" \
        -d '{"message": "Hello, who are you?"}'
   ```

   Or open `http://127.0.0.1:8000/docs` in your browser for an
   interactive Swagger UI to test it visually.

## Putting this on GitHub

1. Create a new repository on GitHub (e.g. `my-open-ai-api`).
2. In your project folder, run:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: open AI chat API"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<repo-name>.git
   git push -u origin main
   ```

## Customizing

- Change `DEFAULT_MODEL` in `main.py` to use a different model.
- Add new endpoints (e.g. `/summarize`, `/code-review`) by writing
  more functions in `main.py`, each calling Ollama with a different prompt.
- To deploy this for free online (not just locally), look into
  Render, Railway, or Fly.io — they have free tiers for small Python apps.

## Notes

- This is **not** affiliated with or built using Anthropic's Claude —
  it's a fully separate, open-source setup using open models via Ollama.
- The first response from a model can be slow while it loads into memory;
  subsequent requests are faster.
