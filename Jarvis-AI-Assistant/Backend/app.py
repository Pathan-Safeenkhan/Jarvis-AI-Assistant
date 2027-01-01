"""
Jarvis Voice UI Backend (app.py)

Run:
    pip install flask
    python app.py
Then open:
    http://127.0.0.1:5000
"""

import asyncio
import io
import os
import re
import threading
import webbrowser
from datetime import datetime
from typing import Dict, Any, Optional

import requests
from flask import Flask, Response, jsonify, render_template, request

try:
    import edge_tts
    EDGE_TTS_AVAILABLE = True
except ImportError:
    edge_tts = None
    EDGE_TTS_AVAILABLE = False

# Import the user's unmodified main.py safely
try:
    import main as jarvis_main
    MAIN_IMPORT_ERROR = None
except Exception as exc:
    jarvis_main = None
    MAIN_IMPORT_ERROR = str(exc)

app = Flask(__name__)

# Serialize local TTS / mic calls so pyttsx3 & SpeechRecognition never collide
audio_lock = threading.Lock()

# Known website triggers mirrored from main.py so the UI can return a clear
# spoken confirmation while still delegating the actual action to main.py
KNOWN_SITES = {
    "google": "Google",
    "firefox": "Firefox",
    "microsoft edge": "Microsoft Edge",
    "edge": "Microsoft Edge",
    "facebook": "Facebook",
    "youtube music": "YouTube Music",
    "youtube": "YouTube",
    "whatsapp": "WhatsApp Web",
    "instagram": "Instagram",
    "code with harry": "CodeWithHarry",
    "codewithharry": "CodeWithHarry",
    "linkedin": "LinkedIn",
    "github": "GitHub",
    "stack overflow": "Stack Overflow",
    "stackoverflow": "Stack Overflow",
    "chatgpt": "ChatGPT",
    "gemini": "Gemini",
    "gmail": "Gmail",
    "google drive": "Google Drive",
    "drive": "Google Drive",
    "google docs": "Google Docs",
    "docs": "Google Docs",
    "google maps": "Google Maps",
    "maps": "Google Maps",
    "twitter": "X",
    "x": "X",
    "reddit": "Reddit",
    "discord": "Discord",
    "spotify": "Spotify",
    "netflix": "Netflix",
    "prime video": "Prime Video",
    "amazon prime": "Prime Video",
    "hotstar": "Hotstar",
    "jiohotstar": "JioHotstar",
    "amazon": "Amazon",
    "flipkart": "Flipkart",
    "swiggy": "Swiggy",
    "zomato": "Zomato",
    "irctc": "IRCTC",
    "paytm": "Paytm",
    "notion": "Notion",
    "canva": "Canva",
    "figma": "Figma",
    "leetcode": "LeetCode",
    "geeksforgeeks": "GeeksforGeeks",
    "gfg": "GeeksforGeeks",
    "w3schools": "W3Schools",
    "mdn": "MDN",
    "wikipedia": "Wikipedia",
    "chess": "Chess.com",
    "twitch": "Twitch",
    "kaggle": "Kaggle",
    "google colab": "Google Colab",
    "colab": "Google Colab",
    "hugging face": "Hugging Face",
    "huggingface": "Hugging Face",
    "streamlit cloud": "Streamlit Cloud",
    "streamlit": "Streamlit",
    "vercel": "Vercel",
    "render": "Render",
    "netlify": "Netlify",
    "replit": "Replit",
    "codepen": "CodePen",
    "docker hub": "Docker Hub",
    "postman": "Postman",
    "openrouter": "OpenRouter",
    "google sheets": "Google Sheets",
    "sheets": "Google Sheets",
    "google slides": "Google Slides",
    "slides": "Google Slides",
    "google calendar": "Google Calendar",
    "calendar": "Google Calendar",
    "google meet": "Google Meet",
    "meet": "Google Meet",
    "google keep": "Google Keep",
    "keep": "Google Keep",
    "google photos": "Google Photos",
    "photos": "Google Photos",
    "google translate": "Google Translate",
    "translate": "Google Translate",
    "google classroom": "Google Classroom",
    "classroom": "Google Classroom",
    "google scholar": "Google Scholar",
    "scholar": "Google Scholar",
    "arxiv": "arXiv",
    "papers with code": "Papers with Code",
    "perplexity": "Perplexity",
    "claude": "Claude",
    "groq": "Groq",
    "telegram": "Telegram",
    "slack": "Slack",
    "zoom": "Zoom",
    "trello": "Trello",
    "jira": "Jira",
    "linear": "Linear",
    "miro": "Miro",
    "excalidraw": "Excalidraw",
    "photopea": "Photopea",
    "soundcloud": "SoundCloud",
}


def detect_open_target(command: str) -> Optional[str]:
    lower = command.lower().strip()
    if lower == "open google":
        return "Google"
    # Sort longest-first so "youtube music" matches before "youtube"
    for key in sorted(KNOWN_SITES.keys(), key=len, reverse=True):
        if f"open {key}" in lower:
            return KNOWN_SITES[key]
    return None


def speak_local_async(text: str) -> None:
    """Optionally speak on the host OS via main.speak without blocking the API."""
    if not jarvis_main or not text:
        return

    def _run():
        with audio_lock:
            try:
                jarvis_main.speak(text)
            except Exception:
                pass

    threading.Thread(target=_run, daemon=True).start()


def get_news_api_key() -> Optional[str]:
    """Use NEWS_API_KEY env var first; otherwise reuse the real News_API key from main.py."""
    env_key = os.getenv("NEWS_API_KEY", "").strip()
    if env_key and env_key.lower() != "your_api_key":
        return env_key

    try:
        main_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")
        if os.path.exists(main_file):
            with open(main_file, "r", encoding="utf-8") as f:
                content = f.read()
            matches = re.findall(r'News_API\s*=\s*["\']([^"\']+)["\']', content)
            for candidate in matches:
                cleaned = candidate.strip()
                if cleaned and cleaned.lower() != "your_api_key":
                    return cleaned
    except Exception:
        pass
    return None


def fetch_news(topic: str) -> Dict[str, Any]:
    """Non-blocking news handler (avoids the blocking input() inside main.py)."""
    api_key = get_news_api_key()
    if not api_key:
        return {
            "reply": (
                f"To read headlines about {topic}, set your NEWS_API_KEY "
                "environment variable before running app.py."
            ),
            "action": "news_missing_key",
            "articles": [],
        }

    try:
        url = (
            "https://newsapi.org/v2/everything"
            f"?q={requests.utils.quote(topic)}&language=en&sortBy=publishedAt&pageSize=3&apiKey={api_key}"
        )
        r = requests.get(url, timeout=8)
        if r.status_code != 200:
            return {
                "reply": "Sorry, I could not fetch the news right now.",
                "action": "news_error",
                "articles": [],
            }
        articles = r.json().get("articles", [])[:3]
        if not articles:
            return {
                "reply": f"Sorry, no news found on {topic}.",
                "action": "news_empty",
                "articles": [],
            }
        titles = [a.get("title", "").strip() for a in articles if a.get("title")]
        spoken = f"Here are the latest headlines on {topic}. " + ". ".join(titles)
        return {
            "reply": spoken,
            "action": "news",
            "articles": [
                {"title": a.get("title"), "url": a.get("url"), "source": (a.get("source") or {}).get("name")}
                for a in articles
            ],
        }
    except Exception as exc:
        return {
            "reply": f"I hit an error while fetching news: {exc}",
            "action": "news_error",
            "articles": [],
        }


def execute_command(raw_command: str, use_local_tts: bool = False) -> Dict[str, Any]:
    """Route a spoken or typed command through main.py safely."""
    command = (raw_command or "").strip()
    if not command:
        return {
            "ok": False,
            "command": "",
            "reply": "I didn't catch a command. Tap the mic and try again.",
            "action": "empty",
        }

    lower = command.lower()
    timestamp = datetime.now().strftime("%I:%M %p")

    if jarvis_main is None:
        return {
            "ok": False,
            "command": command,
            "reply": f"Could not load main.py: {MAIN_IMPORT_ERROR}",
            "action": "import_error",
            "timestamp": timestamp,
        }

    # 1. Website launch commands -> delegate directly to unmodified main.processCommand
    site_label = detect_open_target(command)
    if site_label:
        try:
            jarvis_main.processCommand(command)
            reply = f"Opening {site_label}."
            if use_local_tts:
                speak_local_async(reply)
            return {
                "ok": True,
                "command": command,
                "reply": reply,
                "action": "open_site",
                "target": site_label,
                "timestamp": timestamp,
            }
        except Exception as exc:
            return {
                "ok": False,
                "command": command,
                "reply": f"Couldn't open {site_label}: {exc}",
                "action": "error",
                "timestamp": timestamp,
            }

    # 2. Music playback -> validate song key before delegating to main.processCommand
    if lower.startswith("play "):
        parts = lower.split()
        song_key = parts[1] if len(parts) > 1 else ""
        music_map = getattr(getattr(jarvis_main, "ml", None), "music", {})
        if song_key in music_map:
            try:
                jarvis_main.processCommand(command)
                reply = f"Playing {song_key}."
                if use_local_tts:
                    speak_local_async(reply)
                return {
                    "ok": True,
                    "command": command,
                    "reply": reply,
                    "action": "play_music",
                    "target": song_key,
                    "timestamp": timestamp,
                }
            except Exception as exc:
                return {
                    "ok": False,
                    "command": command,
                    "reply": f"Couldn't play {song_key}: {exc}",
                    "action": "error",
                    "timestamp": timestamp,
                }
        else:
            available = ", ".join(list(music_map.keys())[:6]) or "none loaded"
            reply = f"I couldn't find '{song_key}' in your music library. Available: {available}."
            if use_local_tts:
                speak_local_async(reply)
            return {
                "ok": False,
                "command": command,
                "reply": reply,
                "action": "music_not_found",
                "timestamp": timestamp,
            }

    # 3. News command -> non-blocking wrapper so main.py's input() never freezes the GUI
    if "news" in lower:
        match = re.search(r"news\s+(?:about|on|for)\s+(.+)", lower)
        topic = match.group(1).strip() if match else "technology"
        result = fetch_news(topic)
        if use_local_tts:
            speak_local_async(result["reply"])
        return {
            "ok": result["action"] == "news",
            "command": command,
            "timestamp": timestamp,
            **result,
        }

    # 4. General AI query -> call main.aiProcess directly so we can return text & speak it
    try:
        output = jarvis_main.aiProcess(command)
        if use_local_tts:
            speak_local_async(output)
        return {
            "ok": True,
            "command": command,
            "reply": output,
            "action": "ai_response",
            "timestamp": timestamp,
        }
    except Exception as exc:
        return {
            "ok": False,
            "command": command,
            "reply": f"AI response error: {exc}",
            "action": "error",
            "timestamp": timestamp,
        }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/status")
def status():
    return jsonify({
        "ok": True,
        "main_loaded": jarvis_main is not None,
        "main_error": MAIN_IMPORT_ERROR,
        "has_news_key": bool(get_news_api_key()),
        "edge_tts_available": EDGE_TTS_AVAILABLE,
        "sites_count": len(KNOWN_SITES),
    })


@app.route("/api/command", methods=["POST"])
def api_command():
    payload = request.get_json(silent=True) or {}
    command = payload.get("command", "")
    use_local_tts = bool(payload.get("local_tts", False))
    return jsonify(execute_command(command, use_local_tts=use_local_tts))


@app.route("/api/listen", methods=["POST"])
def api_listen():
    """
    Server-side Python microphone listener (uses main.sr / SpeechRecognition).
    Used when the user switches Mic Engine to 'Python Mic'.
    """
    if jarvis_main is None:
        return jsonify({
            "ok": False,
            "error": f"Could not load main.py: {MAIN_IMPORT_ERROR}",
        }), 500

    with audio_lock:
        try:
            recognizer = jarvis_main.sr.Recognizer()
            with jarvis_main.sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.4)
                audio = recognizer.listen(source, timeout=6, phrase_time_limit=10)
            transcript = recognizer.recognize_google(audio)
            return jsonify({"ok": True, "transcript": transcript})
        except jarvis_main.sr.WaitTimeoutError:
            return jsonify({"ok": False, "error": "No speech detected. Try again."})
        except jarvis_main.sr.UnknownValueError:
            return jsonify({"ok": False, "error": "Sorry, I couldn't understand that."})
        except Exception as exc:
            return jsonify({"ok": False, "error": f"Microphone error: {exc}"})




DEFAULT_NEURAL_VOICE = "en-GB-RyanNeural"
NEURAL_VOICES = [
    {"id": "en-GB-RyanNeural", "label": "Ryan (UK · Jarvis)"},
    {"id": "en-GB-ThomasNeural", "label": "Thomas (UK · Deep)"},
    {"id": "en-IN-PrabhatNeural", "label": "Prabhat (IN · Male)"},
    {"id": "en-IN-NeerjaNeural", "label": "Neerja (IN · Female)"},
    {"id": "en-US-AndrewMultilingualNeural", "label": "Andrew (US · Warm)"},
    {"id": "en-US-AriaNeural", "label": "Aria (US · Female)"},
    {"id": "browser", "label": "Browser Default (Old)"},
]
ALLOWED_VOICE_IDS = {v["id"] for v in NEURAL_VOICES}


async def _synthesize_edge_tts(text: str, voice: str, rate: str = "+4%") -> bytes:
    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate)
    audio_chunks = bytearray()
    async for chunk in communicate.stream():
        if chunk.get("type") == "audio":
            audio_chunks.extend(chunk["data"])
    return bytes(audio_chunks)


@app.route("/api/voices", methods=["GET"])
def api_voices():
    return jsonify({
        "ok": True,
        "available": EDGE_TTS_AVAILABLE,
        "default_voice": DEFAULT_NEURAL_VOICE,
        "voices": NEURAL_VOICES,
    })


@app.route("/api/tts", methods=["POST"])
def api_tts():
    """Synthesize speech using free Microsoft Edge-TTS neural voices (no API key)."""
    if not EDGE_TTS_AVAILABLE:
        return jsonify({
            "ok": False,
            "error": "edge-tts is not installed. Run: pip install edge-tts",
        }), 503

    payload = request.get_json(silent=True) or {}
    text_to_speak = (payload.get("text") or "").strip()
    if not text_to_speak:
        return jsonify({"ok": False, "error": "Empty text"}), 400

    voice = (payload.get("voice") or DEFAULT_NEURAL_VOICE).strip()
    if voice not in ALLOWED_VOICE_IDS:
        voice = DEFAULT_NEURAL_VOICE

    rate = (payload.get("rate") or "+4%").strip()
    if not re.match(r"^[+-]\d{1,2}%$", rate):
        rate = "+4%"

    try:
        audio_bytes = asyncio.run(_synthesize_edge_tts(text_to_speak, voice, rate))
        if not audio_bytes:
            return jsonify({"ok": False, "error": "No audio returned by edge-tts"}), 502
        return Response(audio_bytes, mimetype="audio/mpeg", headers={"Cache-Control": "no-store"})
    except Exception as exc:
        return jsonify({"ok": False, "error": str(exc)}), 500


@app.route("/api/listen-wake", methods=["POST"])
def api_listen_wake():
    """
    Lightweight Python Mic wake-word listener mirroring main.py's while-loop:
    Listens briefly for the wake word "jarvis" (optionally capturing a trailing
    command spoken in the same breath, e.g. "Jarvis open YouTube").
    """
    if jarvis_main is None:
        return jsonify({"ok": False, "wake": False, "error": MAIN_IMPORT_ERROR}), 500

    with audio_lock:
        try:
            recognizer = jarvis_main.sr.Recognizer()
            with jarvis_main.sr.Microphone() as source:
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=1)
            transcript = recognizer.recognize_google(audio)
            match = re.search(r"\b(?:hey\s+)?(?:jarvis|jarves|jarvish)\b[,\s]*(.*)", transcript, re.I)
            if match:
                trailing = (match.group(1) or "").strip()
                return jsonify({"ok": True, "wake": True, "transcript": transcript, "command": trailing})
            return jsonify({"ok": True, "wake": False, "transcript": transcript, "command": ""})
        except (jarvis_main.sr.WaitTimeoutError, jarvis_main.sr.UnknownValueError):
            return jsonify({"ok": True, "wake": False, "transcript": "", "command": ""})
        except Exception as exc:
            return jsonify({"ok": False, "wake": False, "error": str(exc)})


if __name__ == "__main__":
    print("Starting Jarvis Voice UI at http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=False, threaded=True)
