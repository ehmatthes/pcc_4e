import requests

# Request information about Python projects.
url = "https://api.github.com/search/repositories"
params = {
    "q": "language:python stars:>25000",
    "sort": "stars",
}
headers = {
    "X-GitHub-Api-Version": "2026-03-10",
    "Accept": "application/vnd.github+json",
}

response = requests.get(url, params=params, headers=headers, timeout=10)
print(f"Status code: {response.status_code}")
print(f"Rate limit: {response.headers['X-RateLimit-Limit']}")
print(f"Requests remaining: {response.headers['X-RateLimit-Remaining']}")

# Process the information that's returned.
response_data = response.json()
print(f"Total repositories: {response_data['total_count']}")
print(f"Complete results: {not response_data['incomplete_results']}")

# Explore information about the repositories that were returned.
repos = response_data["items"]
print(f"Repositories returned: {len(repos)}")

print("\nSelected information about each repository:")
for repo in repos:
    print(f"\nName: {repo['name']}")
    print(f"Owner: {repo['owner']['login']}")
    print(f"Stars: {repo['stargazers_count']}")
    print(f"Repository: {repo['html_url']}")
    print(f"Description: {repo['description']}")
