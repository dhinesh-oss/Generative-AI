import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from openai import OpenAI, AuthenticationError, RateLimitError, APIConnectionError, APIStatusError

load_dotenv()
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024

DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
SYSTEM_PROMPT = """You are SANA, a friendly and helpful AI assistant.
Explain difficult topics in simple English. If the user asks for Tamil or Tanglish,
reply naturally in that style. For programming questions, provide correct code and
explain how to run it. Be accurate, structured, practical, and honest about uncertainty."""

@app.get("/")
def index():
    return render_template("index.html", default_model=DEFAULT_MODEL)

@app.get("/api/config")
def config():
    return jsonify({"model": DEFAULT_MODEL, "configured": bool(os.getenv("OPENAI_API_KEY", "").strip())})

@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message", "")).strip()
    history = payload.get("history", [])
    model = str(payload.get("model", DEFAULT_MODEL)).strip() or DEFAULT_MODEL
    if not message:
        return jsonify({"error": "Please enter a message."}), 400
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return jsonify({"error": "API key is not configured. Add OPENAI_API_KEY to your .env file or hosting secrets."}), 503
    if not isinstance(history, list):
        history = []
    safe_history = []
    for item in history[-20:]:
        if isinstance(item, dict) and item.get("role") in ("user", "assistant"):
            content = str(item.get("content", ""))[:12000]
            if content:
                safe_history.append({"role": item["role"], "content": content})
    safe_history.append({"role": "user", "content": message[:12000]})
    try:
        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model=model,
            instructions=SYSTEM_PROMPT,
            input=safe_history
        )
        answer = (response.output_text or "").strip() or "I couldn't generate a text response. Please try again."
        return jsonify({"reply": answer, "model": model})
    except AuthenticationError:
        return jsonify({"error": "Authentication failed. Check your API key."}), 401
    except RateLimitError:
        return jsonify({"error": "API quota or rate limit reached. Check your API billing and limits."}), 429
    except APIConnectionError:
        return jsonify({"error": "Could not connect to the AI service. Check your internet connection."}), 502
    except APIStatusError as exc:
        return jsonify({"error": f"AI provider returned HTTP {exc.status_code}. Check the model name and API access."}), 502
    except Exception:
        app.logger.exception("Unexpected chatbot error")
        return jsonify({"error": "Something went wrong while generating a response."}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
