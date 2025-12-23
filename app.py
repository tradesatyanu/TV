from flask import Flask, request
import requests

app = Flask(__name__)

BOT_TOKEN = "8564156087:AAG74eXDANh_zvCJdlZusVjk3zoAPtD7zxM"
CHAT_ID = "1161915241"

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json

    message = data.get("message", "TradingView Alert")

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    requests.post(url, json=payload)
    return "OK"

if __name__ == "__main__":
    app.run()
