# GitHub OAuth Sample Agent

このプロジェクトは、GitHub APIにOAuth認証でアクセスし、ユーザー情報やリポジトリ一覧を取得するPythonエージェントのサンプルです。

## 構成ファイル

```
GithubOAuthSample2/
├── requirements.txt
├── github_agent.py
├── README.md
├── .env
├── .env.example
└── main.py
```

## セットアップ手順

1. GitHubのDeveloper SettingsでOAuthアプリを作成し、クライアントID・シークレットを取得
2. `.env.example`を参考に`.env`を作成し、認証情報を記入
3. 必要なパッケージをインストール  
   ```
   pip install -r requirements.txt
   ```
4. `main.py`を実行  
   ```
   python3 main.py
   ```
   初回実行時は認証画面が表示されるので、指示に従い認証を完了してください

## 参考

- [GitHub OAuth Apps ドキュメント](https://docs.github.com/ja/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps)
