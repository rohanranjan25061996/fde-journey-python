import requests

def get_github_user(username):
    url = f"https://api.github.com/users/{username}"
    
    try:
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            user = response.json()
            print("\n-----Github User Profile---------")
            print(f"Name: {user.get('name') or 'Not available'}")
            print(f"Followers: {user.get('followers')}")
            print(f"Following: {user.get('following')}")
            print(f"Public Repo: {user.get('public_repos')}")
            print(f"Profile URL: {user.get('html_url')}")
        elif response.status_code == 404:
            print("Github User Not Found")
        else:
            print(f"Something went wrong: {response.status_code}")
    except requests.exceptions.RequestException as error:
        print(f"Network error: {error}")

def main():
    username = input("Enter Githu username: ").strip()
    if not username:
        print("Username cannot be empty")
        return
    get_github_user(username)

if __name__ == '__main__':
    main()