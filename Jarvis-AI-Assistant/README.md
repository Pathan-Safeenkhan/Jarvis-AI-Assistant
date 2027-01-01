# Jarvis AI Assistant

An AI-powered voice assistant built with Python and web technologies. The project is designed to provide a voice-first interface for interacting with an AI assistant and triggering useful browser-based commands.

## Features

- Voice input through the browser's Web Speech API (where supported).
- Spoken responses using browser text-to-speech.
- Web-based interface built with HTML, CSS and JavaScript.
- Python backend powered by Flask.
- AI conversation integration through the OpenAI API.
- Voice commands for supported actions such as opening websites.

> Note: Update this feature list so it only describes features that are implemented and working in your current version.

## Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, JavaScript
- **Voice:** Web Speech API (browser support varies)
- **AI:** OpenAI API
- **Version control:** Git and GitHub

## Project Structure

The structure below is an example. Change it to match your actual folders and filenames.

```text
Jarvis-AI-Assistant/
├── backend/
│   ├── app.py
│   └── main.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Jarvis-AI-Assistant.git
cd Jarvis-AI-Assistant
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the location expected by your backend and add your API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

Never commit `.env` or expose API keys in source code. Keep `.env` in `.gitignore`.

### 5. Run the application

The exact command depends on your actual entry-point file. For example, if your Flask application is in `app.py`:

```bash
python app.py
```

Then open the local URL printed by Flask in your browser (commonly `http://127.0.0.1:5000`).

## Browser Compatibility

Speech recognition support differs between browsers. Use a browser that supports the Web Speech API and allow microphone access when prompted. The app may require HTTPS or localhost for microphone access.

## Security

- Store API keys in environment variables.
- Do not commit `.env`, credentials, tokens or private configuration files.
- If a secret is accidentally pushed, revoke or rotate it immediately; deleting it from the latest commit alone may not remove it from Git history.

## Future Improvements

- Add more voice commands and integrations.
- Improve error handling and microphone status feedback.
- Add conversation history and configurable assistant settings.
- Add automated tests and deployment instructions.

## Author

**Pathan Safeenkhan Rizvankhan**

- GitHub: [Pathan-Safeenkhan](https://github.com/Pathan-Safeenkhan)
- LinkedIn: [Profile](https://www.linkedin.com/in/gj-cp-gecpl-2027-039-safeenkhan)
- Email: pathansafeenkhan8@gmail.com

---

If you find this project useful, feel free to star the repository.
