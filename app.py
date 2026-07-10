import json
import os
import time
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, url_for
from google import genai
from google.genai import types


# --------------------------------------------------
# Load environment variables
# --------------------------------------------------

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.1-flash-lite"
)

ENABLE_GOOGLE_SEARCH = (
    os.getenv("ENABLE_GOOGLE_SEARCH", "false").lower() == "true"
)

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY was not found. "
        "Add it to the .env file."
    )


# --------------------------------------------------
# Flask and Gemini setup
# --------------------------------------------------

app = Flask(__name__)

client = genai.Client(api_key=GEMINI_API_KEY)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
HISTORY_FILE = DATA_DIR / "chat_history.json"

DATA_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# Chat history functions
# --------------------------------------------------

def save_history(history):
    """Save conversation history to a JSON file."""

    with open(
        HISTORY_FILE,
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            history,
            file,
            indent=4,
            ensure_ascii=False
        )


def load_history():
    """Load conversation history from the JSON file."""

    if not HISTORY_FILE.exists():
        save_history([])
        return []

    try:
        with open(
            HISTORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:
            history = json.load(file)

        if isinstance(history, list):
            return history

        return []

    except (json.JSONDecodeError, OSError):
        save_history([])
        return []


# --------------------------------------------------
# Prompt construction
# --------------------------------------------------

def build_prompt(history, user_message):
    """Build a prompt using recent conversation history."""

    prompt_lines = [
        "You are a helpful and professional Gemini AI assistant.",
        "Use the conversation history to understand follow-up questions.",
        "Answer clearly, accurately, and concisely.",
        "",
        "Conversation history:"
    ]

    # Use only recent history to reduce token usage
    for item in history[-12:]:
        role = item.get("role", "user")
        message = item.get("message", "")

        if role == "user":
            prompt_lines.append(f"User: {message}")
        else:
            prompt_lines.append(f"Assistant: {message}")

    prompt_lines.append(f"User: {user_message}")
    prompt_lines.append("Assistant:")

    return "\n".join(prompt_lines)


# --------------------------------------------------
# Gemini API functions
# --------------------------------------------------

def generate_without_search(prompt):
    """Generate a normal Gemini response with retry support."""

    max_attempts = 3

    for attempt in range(max_attempts):
        try:
            return client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.7,
                    max_output_tokens=1200,
                    system_instruction=(
                        "You are a professional AI assistant. "
                        "Remember the supplied conversation history. "
                        "Answer clearly and accurately. "
                        "Do not claim to know live information unless "
                        "Google Search grounding is enabled."
                    )
                )
            )

        except Exception as exc:
            error_text = str(exc)

            temporary_error = (
                "503" in error_text
                or "UNAVAILABLE" in error_text
                or "high demand" in error_text.lower()
            )

            if temporary_error and attempt < max_attempts - 1:
                wait_seconds = 3 * (attempt + 1)
                time.sleep(wait_seconds)
                continue

            raise


def generate_with_search(prompt):
    """Generate a Gemini response using Google Search grounding."""

    max_attempts = 3

    for attempt in range(max_attempts):
        try:
            return client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.5,
                    max_output_tokens=1200,
                    tools=[
                        types.Tool(
                            google_search=types.GoogleSearch()
                        )
                    ],
                    system_instruction=(
                        "You are a professional AI assistant with "
                        "Google Search grounding. Use Google Search for "
                        "current information such as prices, weather, "
                        "news, sports, schedules, and recent events. "
                        "Use the supplied conversation history and do "
                        "not invent current facts."
                    )
                )
            )

        except Exception as exc:
            error_text = str(exc)

            temporary_error = (
                "503" in error_text
                or "UNAVAILABLE" in error_text
                or "high demand" in error_text.lower()
            )

            if temporary_error and attempt < max_attempts - 1:
                wait_seconds = 3 * (attempt + 1)
                time.sleep(wait_seconds)
                continue

            raise


def get_gemini_response(history, user_message):
    """
    Generate an answer using memory.

    If Google Search is enabled and fails because of quota or
    availability, the app falls back to normal Gemini mode.
    """

    prompt = build_prompt(history, user_message)

    if ENABLE_GOOGLE_SEARCH:
        try:
            response = generate_with_search(prompt)
        except Exception:
            response = generate_without_search(prompt)
    else:
        response = generate_without_search(prompt)

    if not response.text:
        return (
            "I could not generate a response. "
            "Please try again."
        )

    return response.text.strip()


# --------------------------------------------------
# Flask routes
# --------------------------------------------------

@app.route("/", methods=["GET", "POST"])
def home():
    history = load_history()
    error = None

    if request.method == "POST":
        user_message = request.form.get(
            "message",
            ""
        ).strip()

        if not user_message:
            error = "Please enter a message before sending."

        elif len(user_message) > 5000:
            error = (
                "Your message is too long. "
                "Please keep it below 5000 characters."
            )

        else:
            try:
                assistant_response = get_gemini_response(
                    history,
                    user_message
                )

                current_time = datetime.now().strftime(
                    "%d %b %Y, %I:%M %p"
                )

                history.append({
                    "role": "user",
                    "message": user_message,
                    "timestamp": current_time
                })

                history.append({
                    "role": "assistant",
                    "message": assistant_response,
                    "timestamp": current_time
                })

                save_history(history)

                return redirect(url_for("home"))

            except Exception as exc:
                error_text = str(exc)

                if (
                    "503" in error_text
                    or "UNAVAILABLE" in error_text
                ):
                    error = (
                        "Gemini is currently experiencing high demand. "
                        "Please wait a moment and try again."
                    )

                elif (
                    "429" in error_text
                    or "RESOURCE_EXHAUSTED" in error_text
                ):
                    error = (
                        "The Gemini API quota has been reached. "
                        "Please wait and try again later."
                    )

                else:
                    error = f"Gemini API error: {error_text}"

    return render_template(
        "index.html",
        history=history,
        error=error,
        search_enabled=ENABLE_GOOGLE_SEARCH
    )


@app.route("/clear", methods=["POST"])
def clear_chat():
    """Clear all saved conversation history."""

    save_history([])
    return redirect(url_for("home"))


@app.route("/health")
def health():
    """Health-check route for Render deployment."""

    return {
        "status": "ok",
        "application": "Gemini AI Assistant",
        "model": MODEL_NAME,
        "google_search_enabled": ENABLE_GOOGLE_SEARCH
    }


# --------------------------------------------------
# Run the Flask application
# --------------------------------------------------

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        debug=False
    )