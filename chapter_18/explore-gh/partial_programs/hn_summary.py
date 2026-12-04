from operator import itemgetter
import requests

# Get the top stories on HN right now.
url = "https://hacker-news.firebaseio.com/v0/topstories.json"
response = requests.get(url)
print(f"Status code: {response.status_code}")

# Process information about each submission.
submission_ids = response.json()
submissions = []
for submission_id in submission_ids[:30]:
    # Make a new API call for each submission.
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    response = requests.get(url)
    print(f"id: {submission_id}\tstatus: {response.status_code}")
    submission_data = response.json()

    # Build a dictionary for each article.
    submission = {
        "title": submission_data["title"],
        "hn_link": f"https://news.ycombinator.com/item?id={submission_id}",
        "comments": submission_data.get("descendants", 0),
    }
    submissions.append(submission)

submissions.sort(key=itemgetter("comments"), reverse=True)
for submission in submissions:
    print(f"\nTitle: {submission['title']}")
    print(f"Discussion link: {submission['hn_link']}")
    print(f"Comments: {submission['comments']}")
