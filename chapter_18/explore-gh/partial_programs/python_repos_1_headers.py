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
print(response_data.keys())
