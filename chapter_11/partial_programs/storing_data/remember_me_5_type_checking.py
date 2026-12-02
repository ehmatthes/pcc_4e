from pathlib import Path
import json

def get_stored_username(path: Path) -> str | None:
    """Get a stored username if it's available."""
    if path.exists():
        contents = path.read_text(encoding="utf-8")
        username = json.loads(contents)
        return username

def get_new_username(path):
    """Prompt for a new username."""
    username = input("What's your name? ")
    contents = json.dumps(username)
    path.write_text(contents, encoding="utf-8")
    return username

def greet_user():
    """Greet the user by name."""
    path = Path(__file__).parent / "username.json"
    username = get_stored_username(path)
    if username:
        print(f"Welcome back, {username}!")
    else:
        username = get_new_username(path)
        print(f"We'll remember you when you come back, {username}!")

greet_user()
