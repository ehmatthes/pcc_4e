from pathlib import Path

path = Path("pi_digits.txt")
contents = path.read_text(encoding="utf-8")
print(contents)
