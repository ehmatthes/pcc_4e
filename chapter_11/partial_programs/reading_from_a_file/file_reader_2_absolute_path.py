from pathlib import Path

path = Path(__file__).parent / "pi_digits.txt"
contents = path.read_text(encoding="utf-8").rstrip()
print(contents)
