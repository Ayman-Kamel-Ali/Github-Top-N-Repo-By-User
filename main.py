import requests

def user_repos(user):
    url = f"https://api.github.com/users/{user}/repos"
    headers = {"User-Agent": "Ayman-Repo-Checker"}

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except:
        return []


def top_repos(user, top_n):
    repos = user_repos(user)

    sorted_repos = sorted(
        repos,
        key=lambda r: r.get("stargazers_count", 0),
        reverse=True
    )

    top = sorted_repos[:top_n]
    result = []

    for repo in top:
        name  = repo.get('name')
        stars = repo.get('stargazers_count')
        forks = repo.get('forks_count')
        langs = repo.get('language')
        result.append([name, stars, forks, langs])

    return result


user_name = 'Ayman-Kamel-Ali'
top = 3
print(top_repos(user_name, top))
