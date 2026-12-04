import requests
import plotly.express as px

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
print(f"Complete results: {not response_data['incomplete_results']}")

repos = response_data["items"]
repo_names, stars = [], []
for repo in repos:
    repo_names.append(repo["name"])
    stars.append(repo["stargazers_count"])

# Make the visualization.
fig = px.bar(x=repo_names, y=stars)
fig.show()
