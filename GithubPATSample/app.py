import os
import requests
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")

if not GITHUB_TOKEN:
    print("GITHUB_TOKENが設定されていません。")
    exit(1)

headers = {
    "Authorization": f"token {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

# 自分のユーザー名取得
user_res = requests.get("https://api.github.com/user", headers=headers)
if user_res.status_code != 200:
    print("ユーザー情報の取得に失敗しました。トークンや権限を確認してください。")
    exit(1)
user_json = user_res.json()
username = user_json.get("login", "")

# リポジトリ一覧取得
repos_res = requests.get(f"https://api.github.com/users/{username}/repos", headers=headers)
if repos_res.status_code != 200:
    print("リポジトリ一覧の取得に失敗しました。")
    exit(1)
repos_json = repos_res.json()

print(f"{username} さんのリポジトリ一覧:")
for repo in repos_json:
    print(f"- {repo['full_name']}")
