# GitHub Personal Access Token サンプル（Python）

## 概要

- サーバー側のみでGitHub APIからリポジトリ一覧を取得するサンプルです。
- ユーザーのブラウザ操作やOAuth認可画面は不要です。
- 代わりに「Personal Access Token（PAT）」を使います。

## 使い方

1. **GitHubでPersonal Access Tokenを発行**
   - GitHubの「Settings」→「Developer settings」→「Personal access tokens」→「Tokens (classic)」→「Generate new token」
   - スコープは「repo」または「public_repo」（パブリックのみで良い場合）を選択
   - 発行されたトークンを控えておく

2. **.envファイルを作成**
   ```
   GITHUB_TOKEN=ここに発行したトークンを貼り付け
   ```

3. **Pythonスクリプトを実行**
   ```
   python app.py
   ```

- PATは漏洩すると第三者にアカウント操作される危険があるため、厳重に管理してください。
- この方式は「サーバー側だけでGitHub APIを使いたい」用途に最適です。

## ファイル構成例

```
GithubPATSample/
├── requirements.txt
├── README.md
├── .env
├── app.py
└── .env.example
```
