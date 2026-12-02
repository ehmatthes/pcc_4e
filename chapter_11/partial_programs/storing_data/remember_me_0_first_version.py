from pathlib import Path
import json

username = input("What's your name? ")

path = Path(__file__).parent / "username.json"
contents = json.dumps(username)
path.write_text(contents, encoding="utf-8")

print(f"We'll remember you when you come back, {username}!")
