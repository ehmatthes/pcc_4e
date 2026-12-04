import requests
import json

# Make an API call, and store the response.
url = "https://hacker-news.firebaseio.com/v0/item/49184355.json"
response = requests.get(url)
print(f"Status code: {response.status_code}")

# Explore the structure of the data.
response_data = response.json()
formatted_response = json.dumps(response_data, indent=4)
print(formatted_response)
