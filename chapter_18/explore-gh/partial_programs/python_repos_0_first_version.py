import requests

# Request information about Python projects.
url = "https://api.github.com/search/repositories"
url += "?q=language:python+sort:stars+stars:>25000"

response = requests.get(url)
print(f"Status code: {response.status_code}")

# Process the information that's returned.
response_data = response.json()
print(response_data.keys())
