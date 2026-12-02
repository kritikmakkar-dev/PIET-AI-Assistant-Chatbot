
"""
==========================================
AI College Assistant
Flask Backend
==========================================
"""

from flask import Flask, render_template, request, jsonify
from chatbot import get_bot_response

# Create Flask app
app = Flask(__name__)


# -------------------------------
# Home Page
# -------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# -------------------------------
# Chat API
# -------------------------------

@app.route("/chat", methods=["POST"])
def chat():

    try:

        # Read JSON sent by JavaScript
        data = request.get_json(silent=True)

        if not data:
            return jsonify({
                "response": "Invalid request. Please try again."
            }), 400

        # Get user's message
        user_message = data.get("message", "")

        # Validate message
        if not isinstance(user_message, str) or not user_message.strip():
            return jsonify({
                "response": "Please enter a question."
            }), 400

        # Get chatbot response
        bot_reply = get_bot_response(user_message.strip())

        # Return response
        return jsonify({
            "response": bot_reply
        })

    except Exception as e:

        print("Chat API Error:", e)

        return jsonify({
            "response": "Sorry! Something went wrong. Please try again."
        }), 500


# -------------------------------
# Run Server
# -------------------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
