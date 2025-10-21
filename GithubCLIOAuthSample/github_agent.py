import os
import json
import threading
import webbrowser
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import requests
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("GITHUB_CLIENT_ID")
CLIENT_SECRET = os.getenv("GITHUB_CLIENT_SECRET")
REDIRECT_URI = os.getenv("GITHUB_REDIRECT_URI")
SCOPE = os.getenv("GITHUB_SCOPE", "repo,user")
TOKEN_FILE = "github_token.json"

def get_auth_url(state="random_state"):
    params = {
        "client_id": CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "scope": SCOPE,
        "state": state,
        "allow_signup": "true"
    }
    url = "https://github.com/login/oauth/authorize?" + "&".join([f"{k}={requests.utils.quote(v)}" for k, v in params.items()])
    return url

def get_token_from_code(code):
    url = "https://github.com/login/oauth/access_token"
    headers = {"Accept": "application/json"}
    data = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "code": code,
        "redirect_uri": REDIRECT_URI,
    }
    resp = requests.post(url, headers=headers, data=data)
    resp.raise_for_status()
    return resp.json()["access_token"]

def save_token(token):
    with open(TOKEN_FILE, "w") as f:
        json.dump({"access_token": token}, f)

def load_token():
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, "r") as f:
            return json.load(f)["access_token"]
    return None

def get_github_user(token):
    headers = {"Authorization": f"token {token}"}
    resp = requests.get("https://api.github.com/user", headers=headers)
    resp.raise_for_status()
    return resp.json()

class OAuthCallbackHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == urlparse(REDIRECT_URI).path:
            params = parse_qs(parsed.query)
            if "code" in params:
                self.server.code = params["code"][0]
                self.send_response(200)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write("<h1>認証が完了しました。ウィンドウを閉じてください。</h1>".encode("utf-8"))
            else:
                self.send_response(400)
                self.end_headers()

def run_local_server():
    server_address = ("", urlparse(REDIRECT_URI).port)
    httpd = HTTPServer(server_address, OAuthCallbackHandler)
    httpd.code = None
    thread = threading.Thread(target=httpd.handle_request)
    thread.start()
    return httpd

def authenticate():
    token = load_token()
    if token:
        return token
    auth_url = get_auth_url()
    print("以下のURLにアクセスしてGitHub認証を行ってください：")
    print(auth_url)
    webbrowser.open(auth_url)
    httpd = run_local_server()
    thread = threading.Thread(target=httpd.handle_request)
    thread.start()
    thread.join()
    code = httpd.code
    if not code:
        raise Exception("認証コードの取得に失敗しました")
    token = get_token_from_code(code)
    save_token(token)
    return token
