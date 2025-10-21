# GitHub OAuth サンプル（Python + Flask）

## 必要な準備

1. **GitHubでOAuthアプリを作成し、クライアントID/シークレットを取得**
   - GitHubの「Settings」→「Developer settings」→「OAuth Apps」→「New OAuth App」
   - アプリケーション名・説明・ホームページURLを入力
   - Authorization callback URLに `http://localhost:5000/callback` を指定
   - 作成後、Client IDとClient Secretを取得

2. **.envファイルを作成**
   - `.env.example` をコピーして `.env` を作成し、取得した値を入力

### .envで設定する環境変数の説明

- `GITHUB_CLIENT_ID`  
  GitHubで発行されるOAuthアプリのクライアントID。  
- `GITHUB_CLIENT_SECRET`  
  GitHubで発行されるOAuthアプリのクライアントシークレット。  
- `FLASK_SECRET_KEY`  
  Flaskセッション管理用の秘密鍵。  
  セッション情報（ログイン状態や一時的なデータなど）を暗号化し、改ざんを防ぐために使われます。  
  任意のランダムな文字列を指定してください。  
  **推奨：最低16文字以上、できれば32文字以上の英数字や記号を含むランダムな値**

3. **仮想環境を有効化**
   - macOS/Linux:
     ```
     source .venv/bin/activate
     ```
   - Windows:
     ```
     .venv\Scripts\activate
     ```

4. **依存パッケージのインストール**
   ```
   pip install -r requirements.txt
   ```

5. **アプリの起動**
   ```
   python app.py
   ```
   - ブラウザで `http://localhost:5000` にアクセス

6. **GitHubでログインし、自分のリポジトリ一覧が表示されることを確認**

## 注意事項
- GitHubのOAuth認証フローを利用するため、GitHubアカウントの2段階認証にも対応しています。
- 「repo」スコープを利用するため、認証時にリポジトリ情報へのアクセス許可が求められます。

- この仕組みにより、アプリはユーザーのパスワードを直接扱わずに、GitHubの認証・認可を安全に利用できます。

## ファイル構成例

```
GithubOAuthSample/
├── requirements.txt
├── README.md
├── .env
├── app.py
└── .env.example
```
