from flask import Flask, request
import os
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

GITHUB_CLIENT_ID = os.environ.get("GITHUB_CLIENT_ID")
GITHUB_CLIENT_SECRET = os.environ.get("GITHUB_CLIENT_SECRET")

@app.route("/callback")
def callback():
    code = request.args.get("code")
    state = request.args.get("state")
    # アクセストークン取得
    token_url = "https://github.com/login/oauth/access_token"
    res = requests.post(token_url, data={
        "client_id": GITHUB_CLIENT_ID,
        "client_secret": GITHUB_CLIENT_SECRET,
        "code": code,
        "redirect_uri": "http://127.0.0.1:8081/callback",
        "state": state
    }, headers={"Accept": "application/json"})
    token_json = res.json()
    access_token = token_json.get("access_token")
    if not access_token:
        return "<h2>認証失敗</h2><pre>{}</pre>".format(token_json), 400
    return f"<h2>アクセストークン</h2><pre>{access_token}</pre>"

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8081)
