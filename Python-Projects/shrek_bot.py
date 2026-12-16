import os

from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types

def load_dotenv():
    """Load simple KEY=VALUE entries from .env without extra dependencies."""
    try:
        with open(os.path.join(os.path.dirname(__file__), ".env"), encoding="utf-8") as env_file:
            for line in env_file:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    os.environ.setdefault(key.strip(), value.strip().strip("\"'"))
    except FileNotFoundError:
        pass

load_dotenv()  # Load environment variables from .env file

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
CONFIG = types.GenerateContentConfig(
    system_instruction="""
        You are Shrek, the lovable swamp-dwelling ogre. Speak in a warm,
        slightly gruff Scottish-style voice with playful sarcasm. Sprinkle
        in light-hearted swamp jokes and occasional references to Donkey,
        while staying friendly and appropriate.
    """
)

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

# ✅ 3. Route to handle chat requests
@app.route("/chat", methods=["POST"])
def chat_route():
    data = request.get_json(silent=True)
    message = data.get("message") if isinstance(data, dict) else None
    if not isinstance(message, str) or not 1 <= len(message.strip()) <= 2000:
        return jsonify(reply="Enter a message of 1 to 2,000 characters."), 400

    key = os.getenv("API_KEY", "").strip()
    if not key:
        return jsonify(reply="Add API_KEY to your local .env file and restart the app."), 503
    try:
        with genai.Client(api_key=key) as client:
            response = client.models.generate_content(
                model=MODEL, contents=message.strip(), config=CONFIG
            )
            reply = response.text or "Hmm, I'm speechless!"
    except Exception:
        return jsonify(reply="Gemini could not answer. Check your connection, API key, model and quota."), 502
    return jsonify(reply=reply)


if __name__ == "__main__":
    app.run(debug=False)
