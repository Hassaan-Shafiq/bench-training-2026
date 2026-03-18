import json
import requests

r = requests.get('https://api.github.com/users/Hassaan-Shafiq')

if r.status_code == 404:
    print("Error: User not found")
elif r.status_code == 403:
    print("Error: Rate limit exceeded. Try again later or use a token.")
else:
    data= json.loads(r.text)
    username = data.get("login")
    bio = data.get("bio")
    public_repos_count = data.get("public_repos")
    followers = data.get("followers")

    repos_url = data.get("repos_url")
    repos_response = requests.get(repos_url)
    repos_data = repos_response.json()


    repos_sorted = sorted(repos_data, key=lambda x: x["stargazers_count"], reverse=True)

    top_5_repos = repos_sorted[:5]
    print("Username:", username)
    print("Bio:", bio)
    print("Public repos:", public_repos_count)
    print("Followers:", followers)
    print("\nTop 5 repos by stars:")
    for repo in top_5_repos:
        print(f"{repo['name']} - Stars: {repo['stargazers_count']} - Language: {repo['language']}")