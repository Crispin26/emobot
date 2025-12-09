# src/responses_llm.py
import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "deepseek-r1:7b"

SYSTEM_STYLE = (
    "You are a friendly, empathetic robot companion. "
    "Respond briefly (1-2 sentences), supportive, and safe."
)

def build_prompt(emotion: str, user_input: str) -> str:
    return (
        f"{SYSTEM_STYLE}\n\n"
        f"User emotion: {emotion}\n"
        f"User said: {user_input}\n\n"
        f"Your response:"
    )

def get_response_llm(emotion: str, user_input: str) -> str:
    prompt = build_prompt(emotion, user_input)
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.7,
            "num_ctx": 4096,
            "top_p": 0.9
        }
    }
    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=60)
        r.raise_for_status()
        data = r.json()
        return data.get("response", "").strip() or "I'm listening."
    except Exception:
        return "I’m here. Could you say that again?"
