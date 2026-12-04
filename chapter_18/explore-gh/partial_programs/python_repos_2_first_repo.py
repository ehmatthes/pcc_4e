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
print(f"\nKeys: {len(repo)}")
for key in sorted(repo.keys()):
    print(key)
