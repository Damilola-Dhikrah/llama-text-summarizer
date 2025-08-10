from fastapi import FastAPI, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# Allow Streamlit (localhost:8501) to call FastAPI (localhost:8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://127.0.0.1:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama2"

@app.post("/summarize/")
def summarize(text: str = Form(...)):
    if not text.strip():
        raise HTTPException(status_code=400, detail="Text is empty.")

    prompt = (
        "Summarize the following text in 3–5 sentences. Be clear and concise.\n\n"
        f"Text:\n{text}"
    )

    try:
        r = requests.post(
            OLLAMA_URL,
            json={"model": MODEL_NAME, "prompt": prompt, "stream": False},
            timeout=120,
        )
        r.raise_for_status()
        data = r.json()
        summary = data.get("response", "").strip()
        if not summary:
            raise HTTPException(status_code=500, detail="No summary produced.")
        return {"summary": summary}
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Ollama connection error: {e}")
