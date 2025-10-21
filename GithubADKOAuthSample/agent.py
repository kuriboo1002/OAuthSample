import os
import logging
import requests
import secrets
import urllib.parse

from google.adk.agents.llm_agent import LlmAgent
from google.genai.types import ThinkingConfig
from google.adk.planners import BuiltInPlanner

from dotenv import load_dotenv
load_dotenv()

# ロガーの基本的な設定
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 環境変数からGitHub OAuth Appの認証情報を取得します。
# このスクリプトを実行する前に、ご自身の環境でこれらの変数を設定してください。
GITHUB_CLIENT_ID = os.environ.get("GITHUB_CLIENT_ID")
GITHUB_CLIENT_SECRET = os.environ.get("GITHUB_CLIENT_SECRET")

def login() -> dict:
    """
    ADKツール: GitHub認可URLを生成し、stateも自動発行
    Returns:
        dict: 認可URLとstate
    """
    state = secrets.token_urlsafe(16)
    params = {
        "client_id": GITHUB_CLIENT_ID,
        "redirect_uri": "http://127.0.0.1:8081/callback",
        "scope": "repo",
        "state": state
    }
    auth_url = "https://github.com/login/oauth/authorize?" + urllib.parse.urlencode(params)
    return {
        "status": "success",
        "auth_url": auth_url,
        "state": state
    }

def get_repos(access_token: str) -> dict:
    """
    ADKツール: GitHub APIでユーザーのリポジトリ一覧を取得
    Args:
        access_token (str): GitHubアクセストークン
    Returns:
        dict: ユーザー名とリポジトリ一覧
    """
    headers = {"Authorization": f"token {access_token}"}
    user_res = requests.get("https://api.github.com/user", headers=headers)
    if user_res.status_code != 200:
        return {"status": "error", "error_message": "ユーザー情報取得失敗"}
    user_json = user_res.json()
    repos_res = requests.get("https://api.github.com/user/repos", headers=headers)
    if repos_res.status_code != 200:
        return {"status": "error", "error_message": "リポジトリ一覧取得失敗"}
    repos_json = repos_res.json()
    repo_list = [repo["full_name"] for repo in repos_json]
    return {
        "status": "success",
        "user": user_json.get("login", "GitHub User"),
        "repos": repo_list
    }

# Step 1: Create a ThinkingConfig
thinking_config = ThinkingConfig(
    include_thoughts=True,   # Ask the model to include its thoughts in the response
    thinking_budget=256      # Limit the 'thinking' to 256 tokens (adjust as needed)
)
logger.debug("ThinkingConfig:", thinking_config)

# Step 2: Instantiate BuiltInPlanner
planner = BuiltInPlanner(
    thinking_config=thinking_config
)
logger.debug("BuiltInPlanner created.")

# Step 3: Wrap the planner in an LlmAgent
root_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="github_repo_agent",
    instruction="GitHubのOAuth認証を行い、認証されたユーザーのリポジトリ一覧を取得して表示します。"
                "ツールの利用順は login → get_repos です。"
                "stateはクライアント側（loginツール）で発行し、GitHubから返されるのはcodeのみです。"
                "callbackはFlaskサーバー側で処理します。",
    planner=planner,
    tools=[login, get_repos]
)
