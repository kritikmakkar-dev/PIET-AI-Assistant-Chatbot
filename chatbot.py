
"""
==========================================
AI College Assistant
chatbot.py
==========================================
"""

from google import genai
from google.genai import errors
import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# -----------------------------
# Gemini Client
# -----------------------------

client = genai.Client(api_key=GEMINI_API_KEY)

# -----------------------------
# Load FAQ File
# -----------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FAQ_PATH = os.path.join(BASE_DIR, "data", "faq.json")

with open(FAQ_PATH, "r", encoding="utf-8") as file:
    faq_data = json.load(file)


# -----------------------------
# Search FAQ
# -----------------------------

def search_faq(user_message):

    question = user_message.lower()

    for key in faq_data:

        if key.lower() in question:
            return faq_data[key]

    return None


# -----------------------------
# Gemini Response
# -----------------------------

def ask_gemini(user_message):

    prompt = f"""
You are an AI College Assistant.

Rules:

- Answer politely.
- Help students.
- Keep answers short.

Student Question:

{user_message}
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if response.text:
            return response.text

        return "Sorry, I couldn't generate a response. Please try again."

    except errors.APIError as e:

        print("Gemini API Error:", e)

        if e.code == 503:
            return (
                "Sorry! Our AI service is temporarily experiencing "
                "high demand. Please try again in a few moments."
            )

        elif e.code == 429:
            return (
                "Sorry! Our AI service has reached its usage limit. "
                "Please try again later."
            )

        else:
            return (
                "Sorry! I'm unable to process your question right now. "
                "Please try again later."
            )

    except Exception as e:

        print("Unexpected Gemini Error:", e)

        return (
            "Something went wrong while processing your question. "
            "Please try again."
        )


# -----------------------------
# Main Function
# -----------------------------

def get_bot_response(user_message):

    # Step 1: Search FAQ

    answer = search_faq(user_message)

    if answer:
        return answer

    # Step 2: Use Gemini if FAQ answer is unavailable

    return ask_gemini(user_message)
