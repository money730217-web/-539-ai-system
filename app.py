from flask import Flask
import random, requests, datetime

app = Flask(__name__)

LINE_TOKEN = "你的TOKEN"
USER_ID = "你的USER_ID"

def generate():
    return sorted(random.sample(range(1,40),5))

def send_line(msg):
    url = "https://api.line.me/v2/bot/message/push"
    headers = {
        "Authorization": f"Bearer {LINE_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "to": USER_ID,
        "messages": [{"type":"text","text":msg}]
    }
    requests.post(url, headers=headers, json=data)

@app.route("/")
def run():
    nums = generate()
    msg = f"今彩539號碼：{nums}"
    send_line(msg)
    return "OK"

app.run(host="0.0.0.0", port=10000)
