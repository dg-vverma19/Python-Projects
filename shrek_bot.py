import os

from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os as os

def load_dotenv():
    """Load simple KEY=VALUE entries from .env without extra dependencies."""
    try:
        with open(".env", encoding="utf-8") as env_file:
            for line in env_file:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    os.environ.setdefault(key.strip(), value.strip().strip("\"'"))
    except FileNotFoundError:
        pass

load_dotenv()  # Load environment variables from .env file

# ensure that dotenv works


# python AI_Club_Practice\shrek_bot.py
# USE THIS TO RUN FILE

genai.configure(api_key=os.getenv("API_KEY"))

model = genai.GenerativeModel(
    "gemini-2.5-flash",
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
    user_msg = request.json.get("message", "")
    try:
        response = model.generate_content(user_msg)
        reply = response.text if response and response.text else "Hmm, I'm speechless!"
    except Exception as e:
        reply = f"(Error talking to the swamp): {e}"
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
