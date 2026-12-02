from pathlib import Path
import json

def get_stored_username(path):
    """Get a stored username if it's available."""
    if path.exists():
        contents = path.read_text(encoding="utf-8")
        username = json.loads(contents)
        return username

def greet_user():
    """Greet the user by name."""
    path = Path(__file__).parent / "username.json"
    username = get_stored_username(path)
    if username:
        print(f"Welcome back, {username}!")
    else:
        username = input("What's your name? ")
        contents = json.dumps(username)
        path.write_text(contents, encoding="utf-8")
        print(f"We'll remember you when you come back, {username}!")

greet_user()
