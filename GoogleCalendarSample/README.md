# Google Calendar Sample Agent

このプロジェクトは、Googleカレンダーから予定データを取得するPythonエージェントのサンプルです。

## 構成ファイル

```
GoogleCalendarSample/
├── calendar_agent.py
├── requirements.txt
├── README.md
├── .env
├── .env.example
└── main.py
```

## セットアップ手順

1. Google Cloud Consoleで「デスクトップアプリ」タイプのOAuthクライアントIDを作成し、クライアントID・シークレットを取得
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

- [Google Cloud Tools: Application Integration Toolset](https://google.github.io/adk-docs/tools/google-cloud-tools/#create-an-application-integration-toolset)
- [Google Calendar API Python Quickstart](https://developers.google.com/calendar/api/quickstart/python)
