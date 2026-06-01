from flask import Flask, request
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running"

TOKEN = "8949355852:AAE4qG2r6rcSpWPe7gWAOFh1nrO8yjQiKP8"
CHAT_ID = "6987618307"

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=data)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json

    symbol = data.get("symbol")
    signal = data.get("signal")
    price = data.get("price")

    msg = f"""
TRADING SIGNAL

Pair: {symbol}
Signal: {signal}
Price: {price}
"""

    send_telegram(msg)

    return {"status": "ok"}

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)