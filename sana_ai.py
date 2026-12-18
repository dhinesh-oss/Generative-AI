"""
SANA AI - Enhanced Generative AI Chatbot
---------------------------------------
Features:
- OpenAI Responses API
- Multi-turn conversation memory during the session
- Save conversation to a JSON file
- Clear chat, help, change model, exit commands
- Friendly error messages
- API key loaded securely from .env or environment variable

Setup (Windows PowerShell):
    py -m pip install -r requirements.txt
    Copy-Item .env.example .env
    # Open .env and paste your NEW API key after OPENAI_API_KEY=
    py sana_ai.py

IMPORTANT:
- Revoke any API key that was exposed in a chat, screenshot, or public file.
- Never upload .env to GitHub or share it.
- API usage may cost money depending on your account and model.
"""

import json
import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, AuthenticationError, RateLimitError, APIConnectionError, APIStatusError

# Load secret key from .env (recommended) or system environment.
load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY", "").strip()

# Change this if your API account does not have access to the selected model.
DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")

ASSISTANT_INSTRUCTIONS = """
You are SANA, a friendly and helpful AI assistant.
- Explain difficult topics in simple English.
- If the user asks for Tamil or Tanglish, reply in that style.
- For programming questions, give correct code and explain how to run it.
- Do not pretend to know facts you cannot verify.
- Keep answers clear, structured, and practical.
"""

MAX_HISTORY_MESSAGES = 20  # Keeps the latest 10 user/assistant pairs in the prompt.


def create_client():
    if not API_KEY:
        print("\nAPI KEY NOT FOUND.")
        print("1. Open the .env file in this project folder.")
        print("2. Set OPENAI_API_KEY=your_new_api_key")
        print("3. Save the file and run this program again.\n")
        raise SystemExit(1)

    return OpenAI(api_key=API_KEY)


def save_chat(history):
    """Save this session's conversation as a timestamped JSON file."""
    folder = Path("chat_history")
    folder.mkdir(exist_ok=True)

    filename = folder / f"sana_chat_{datetime.now():%Y%m%d_%H%M%S}.json"
    data = {
        "assistant": "SANA AI",
        "saved_at": datetime.now().isoformat(timespec="seconds"),
        "messages": history,
    }

    with filename.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

    print(f"\nChat saved to: {filename}\n")


def ask_sana(client, history, model):
    """Send the current conversation to the OpenAI Responses API."""
    response = client.responses.create(
        model=model,
        instructions=ASSISTANT_INSTRUCTIONS,
        input=history[-MAX_HISTORY_MESSAGES:],
    )
    answer = (response.output_text or "").strip()

    if not answer:
        return "I did not receive a text response. Please try again."

    return answer


def show_help():
    print("""
SANA AI COMMANDS
/help       Show commands
/clear      Clear current conversation memory
/save       Save conversation to a JSON file
/model      Show current model
/model NAME Change model for this session
/exit       Save and close SANA AI

Tip: Ask questions normally. Do not enter passwords or confidential information.
""")


def main():
    client = create_client()
    model = DEFAULT_MODEL
    history = []

    print("=" * 58)
    print("                 SANA AI CHATBOT")
    print("=" * 58)
    print(f"Model: {model}")
    print("Type /help to see commands. Type /exit to close.")
    print("")

    while True:
        try:
            user_text = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n")
            if history:
                save_chat(history)
            print("SANA: Goodbye!")
            break

        if not user_text:
            continue

        command = user_text.lower()

        if command == "/exit":
            if history:
                save_chat(history)
            print("SANA: Goodbye! Have a great day.")
            break

        if command == "/help":
            show_help()
            continue

        if command == "/clear":
            history.clear()
            print("SANA: Conversation memory cleared.\n")
            continue

        if command == "/save":
            if history:
                save_chat(history)
            else:
                print("SANA: There is no conversation to save yet.\n")
            continue

        if command == "/model":
            print(f"Current model: {model}\n")
            continue

        if command.startswith("/model "):
            new_model = user_text.split(" ", 1)[1].strip()
            if new_model:
                model = new_model
                print(f"SANA: Model changed to {model}\n")
            else:
                print("Usage: /model MODEL_NAME\n")
            continue

        history.append({"role": "user", "content": user_text})

        try:
            print("\nSANA: ", end="", flush=True)
            answer = ask_sana(client, history, model)
            print(answer + "\n")
            history.append({"role": "assistant", "content": answer})

            # Trim stored prompt history to a manageable size.
            if len(history) > MAX_HISTORY_MESSAGES:
                history = history[-MAX_HISTORY_MESSAGES:]

        except AuthenticationError:
            history.pop()
            print("\nAuthentication failed. Check your NEW API key in .env.\n")
        except RateLimitError:
            history.pop()
            print("\nRate limit or quota reached. Check API billing, usage, and limits.\n")
        except APIConnectionError:
            history.pop()
            print("\nCould not connect. Check your internet connection and try again.\n")
        except APIStatusError as error:
            history.pop()
            print(f"\nOpenAI API error (HTTP {error.status_code}): {error}\n")
            print("If the model is unavailable, set OPENAI_MODEL to a model enabled for your API account.\n")
        except Exception as error:
            history.pop()
            print(f"\nUnexpected error: {error}\n")


if __name__ == "__main__":
    main()
