from pathlib import Path

path = Path(__file__).parent / "alice.txt"
try:
    contents = path.read_text(encoding="utf-8")
except FileNotFoundError:
    print(f"Sorry, this file does not exist:\n {path}")
