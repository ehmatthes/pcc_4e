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

# Process the information that's returned.
response_data = response.json()
print(f"Total repositories: {response_data['total_count']}")
print(f"Complete results: {not response_data['incomplete_results']}")

# Explore information about the repositories that were returned.
repos = response_data["items"]
print(f"Repositories returned: {len(repos)}")

# Examine the first repository.
repo = repos[0]

print("\nSelected information about the first repository:")
print(f"Name: {repo['name']}")
print(f"Owner: {repo['owner']['login']}")
print(f"Stars: {repo['stargazers_count']}")
print(f"Repository: {repo['html_url']}")
print(f"Created: {repo['created_at']}")
print(f"Updated: {repo['updated_at']}")
print(f"Description: {repo['description']}")
