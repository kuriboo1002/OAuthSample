import os
from flask import Flask, redirect, url_for, session, request, render_template_string
from dotenv import load_dotenv
import requests
import secrets

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", secrets.token_urlsafe(32))

GITHUB_CLIENT_ID = os.environ.get("GITHUB_CLIENT_ID")
GITHUB_CLIENT_SECRET = os.environ.get("GITHUB_CLIENT_SECRET")
GITHUB_AUTHORIZE_URL = "https://github.com/login/oauth/authorize"
GITHUB_TOKEN_URL = "https://github.com/login/oauth/access_token"
GITHUB_API_URL = "https://api.github.com"

@app.route("/")
def index():
    if "github_token" not in session:
        return render_template_string(
            "<a href='{{ url_for(\"login\") }}'>GitHubでログイン</a>"
        )
    return redirect(url_for("repos"))

@app.route("/login")
def login():
    state = secrets.token_urlsafe(16)
    session["oauth_state"] = state
    # リダイレクトURIを127.0.0.1で明示的に指定
    redirect_uri = "http://127.0.0.1:5050/callback"
    params = {
        "client_id": GITHUB_CLIENT_ID,
        "redirect_uri": redirect_uri,
        "scope": "repo",
        "state": state
    }
    url = requests.Request("GET", GITHUB_AUTHORIZE_URL, params=params).prepare().url
    session["redirect_uri"] = redirect_uri
    return redirect(url)

@app.route("/callback")
def callback():
    code = request.args.get("code")
    state = request.args.get("state")
    if state != session.get("oauth_state"):
        return "State mismatch", 400
    redirect_uri = session.get("redirect_uri", "http://127.0.0.1:5050/callback")
    token_res = requests.post(
        GITHUB_TOKEN_URL,
        headers={"Accept": "application/json"},
        data={
            "client_id": GITHUB_CLIENT_ID,
            "client_secret": GITHUB_CLIENT_SECRET,
            "code": code,
            "redirect_uri": redirect_uri,
            "state": state
        }
    )
    token_json = token_res.json()
    access_token = token_json.get("access_token")
    if not access_token:
        return "認証失敗", 400
    session["github_token"] = access_token
    return redirect(url_for("repos"))

@app.route("/repos")
def repos():
    if "github_token" not in session:
        return redirect(url_for("index"))
    headers = {"Authorization": f"token {session['github_token']}"}
    user_res = requests.get(f"{GITHUB_API_URL}/user", headers=headers)
    user_json = user_res.json()
    repos_res = requests.get(f"{GITHUB_API_URL}/user/repos", headers=headers)
    repos_json = repos_res.json()
    repo_list = [repo["full_name"] for repo in repos_json]
    return render_template_string(
        "<h2>{{ user }}</h2><h3>あなたのリポジトリ一覧</h3><ul>{% for repo in repos %}<li>{{ repo }}</li>{% endfor %}</ul><a href='{{ url_for(\"logout\") }}'>ログアウト</a>",
        user=user_json.get("login", "GitHub User"),
        repos=repo_list
    )

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True, port=5050)
