import requests
import plotly.express as px

# Request information about Python projects.
url = "https://api.github.com/search/repositories"
params = {
    "q": "chess language:python stars:>10 pushed:>=2025-08-16",
    "sort": "stars",
    "per_page": 25,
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
repo_links, stars, hover_texts = [], [], []
for repo in repos:
    # Turn repo names into active links.
    repo_name = repo["name"]
    repo_url = repo["html_url"]
    repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
    repo_links.append(repo_link)

    stars.append(repo["stargazers_count"])

    # Build hover texts.
    owner = repo["owner"]["login"]
    description = repo["description"]
    hover_text = f"{owner}<br />{description}"
    hover_texts.append(hover_text)

# Make the visualization.
fig = px.bar(x=repo_links, y=stars, template="seaborn",
    hover_name=hover_texts)
fig.update_traces(
    marker_color="steelblue",
    marker_opacity=0.8,
)
fig.update_layout(
    title="Most-Starred Python Projects on GitHub",
    xaxis_title="Repository",
    yaxis_title="Stars",
    title_font_size=28,
    xaxis_title_font_size=20,
    yaxis_title_font_size=20,
    xaxis_showgrid=False,
)
fig.show()
