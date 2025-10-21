# GitHubリポジトリ一覧取得エージェント

このプロジェクトは、Agent Deployment Kit (ADK) と Flask を利用して、GitHubのOAuth認証を行い、認証されたユーザーのリポジトリ一覧を取得するPythonエージェントです。

## 概要

- .envファイルからGITHUB_CLIENT_ID/GITHUB_CLIENT_SECRETを自動取得します。
- Flaskサーバーは http://127.0.0.1:8081 でバインドし、/callback でアクセストークンのみを画面表示します。
- ADKエージェントのloginツールのredirect_uriも http://127.0.0.1:8081/callback で統一してください。
- start_all.sh でFlaskとADKを同時起動できます。

## 1. 前提条件

- Python 3.9 以降
- pip (Python パッケージインストーラー)

## 2. セットアップ

### ステップ1: ライブラリのインストール

```sh
pip install google-adk requests python-dotenv flask
```

### ステップ2: .envファイルの作成

GithubADKOAuthSample/.env に以下を記載してください。

```
GITHUB_CLIENT_ID=あなたのClient ID
GITHUB_CLIENT_SECRET=あなたのClient Secret
```

### ステップ3: GitHub OAuth Appの作成

1. GitHubにログインし、[Settings] > [Developer settings] > [OAuth Apps] へ。
2. [New OAuth App] をクリック。
3. 以下を入力:
   - Application name: 任意
   - Homepage URL: 任意
   - Authorization callback URL: **http://127.0.0.1:8081/callback**
4. [Register application] をクリックし、Client ID/Secretを取得。

## 3. 実行方法

```sh
chmod +x start_all.sh
./start_all.sh
```

- Flaskサーバーが127.0.0.1:8081で起動し、ADKエージェントも同時に起動します。

## 4. 認証フローと使い方

1. ターミナルで「リポジトリ一覧を取得して」などと入力
2. 認証URLが表示されるのでブラウザでアクセス
3. GitHub認証後、**http://127.0.0.1:8081/callback** にリダイレクトされ、画面にアクセストークンが表示される
4. そのアクセストークンをADKエージェントに入力
5. リポジトリ一覧が取得・表示される

## 5. 注意点

- redirect_uriは必ず「http://127.0.0.1:8081/callback」で統一してください（localhostやポート違いは不可）。
- .envファイルのClient ID/SecretはGitHub OAuth Appで登録したものと完全一致させてください。
- Flaskサーバーは `app.run(host="127.0.0.1", port=8081)` でバインドしています。

## 6. ファイル構成例

```
GithubADKOAuthSample/
├── agent.py
├── flask_callback.py
├── .env
├── README.md
├── requirements.txt
└── start_all.sh
```

---
