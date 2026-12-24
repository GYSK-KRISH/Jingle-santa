import os
from flask import Flask
from flask import render_template
from flask import request
from flask import jsonify
from dotenv import load_dotenv
from slack_sdk import WebClient

load_dotenv()

app = Flask(__name__)

@app.route("/")

def index():
    return render_template("index.html")

@app.route("/send-message", methods=["POST"])
def send_message():

    data = request.get_json()

    name = data.get("name", "").strip()
    message = data.get("message", "").strip()

    if name == "" or message == "":
        return jsonify({"message": "Please fill both boxes"}), 400

    token = os.getenv("SLACK_BOT_TOKEN")
    channel = os.getenv("SLACK_CHANNEL_ID")

    if not token or not channel:
        return jsonify({"message": "......"}), 500

    client = WebClient(token=token)

    client.chat_postMessage(
        channel=channel,
        text=f"NEW CHRISTMAS WISH\nFrom: {name}\nMessage: {message} :cat-heart: "
    )

    return jsonify({"message": "Message sent to Slack!"})


if __name__ == "__main__":
    app.run(debug=True)