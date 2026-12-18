# SANA AI — Enhanced Python Chatbot

## 1. Install
Open PowerShell in this folder and run:

```powershell
py -m pip install -r requirements.txt
```

## 2. Configure your API key
Copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
```

Open `.env` in VS Code and paste your NEW OpenAI API key after `OPENAI_API_KEY=`.
Do not add quotes. Do not share `.env`.

If a key was exposed in a message or screenshot, revoke it and create a new one first.

## 3. Run

```powershell
py sana_ai.py
```

## Commands
- `/help` — show commands
- `/clear` — clear current session conversation
- `/save` — save conversation to JSON
- `/model` — show model
- `/model MODEL_NAME` — change model
- `/exit` — save and close

## Notes
- This uses the OpenAI Responses API.
- API calls require internet access and API billing/available quota.
- The model configured in `.env.example` is a default. If your API account cannot access it, replace `OPENAI_MODEL` with a model available to your account.
- Chat history is kept in memory while the program runs. `/save` writes a JSON copy into `chat_history/`.
