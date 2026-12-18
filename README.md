# SANA AI — Full HTML, CSS & JavaScript Website

A futuristic responsive chatbot website powered by your Python SANA AI backend and the OpenAI Responses API.

## Features
- Custom HTML/CSS/JavaScript interface with responsive futuristic styling
- Flask Python backend using the OpenAI Responses API
- Conversation history saved in the browser (localStorage)
- Tamil and Tanglish supported through assistant instructions; use the prompt to request a language
- Model selector (choose a model available to your API account)
- Dark/light appearance toggle
- Export current conversation or all saved conversations as JSON
- Browser voice input (Chrome/Edge Speech Recognition support varies by browser and language)
- Browser text-to-speech output
- API key kept on the server; never expose it in frontend JavaScript

## Run locally (Windows PowerShell)
1. Install Python 3.10+.
2. Open this folder in VS Code.
3. Create and activate a virtual environment (optional but recommended):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

4. Copy `.env.example` to `.env` and add your own API key:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set `OPENAI_API_KEY` and a model available to your API account.

5. Start the website:

```powershell
py app.py
```

Open http://127.0.0.1:5000.

## Deploy on Render
1. Push this project folder to a GitHub repository. Do **not** upload `.env` or any API key.
2. Create a new Web Service at https://render.com/ and connect the repository.
3. Runtime: Python. Build command: `pip install -r requirements.txt`.
4. Start command: `gunicorn app:app`.
5. Add environment variables in the hosting dashboard: `OPENAI_API_KEY` and `OPENAI_MODEL`.
6. Deploy. Render will provide a public `https://...onrender.com` URL.

You can also deploy on another Python host that supports Flask and Gunicorn. Streamlit Community Cloud is designed for Streamlit apps, so this Flask/HTML project should use a Flask-compatible host such as Render.

## Notes
- Browser chat history is stored in that browser's localStorage, not a shared server database. It remains on that device/browser unless cleared.
- Voice input depends on browser support and microphone permission. Browser speech recognition may send audio to the browser vendor's recognition service.
- Voice output uses the browser's built-in speech synthesis.
- Model names and API access vary. Change `OPENAI_MODEL` to a model enabled for your account.
- API usage may incur charges. Never publish your API key.
