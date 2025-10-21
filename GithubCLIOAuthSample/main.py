from github_agent import authenticate, get_github_user

def main():
    token = authenticate()
    user = get_github_user(token)
    print("GitHubユーザー情報:")
    print(f"ユーザー名: {user.get('login')}")
    print(f"名前: {user.get('name')}")
    print(f"公開リポジトリ数: {user.get('public_repos')}")
    print(f"プロフィールURL: {user.get('html_url')}")

if __name__ == "__main__":
    main()
