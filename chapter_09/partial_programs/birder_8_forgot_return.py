def report_observation(bird: str, count: int = 1) -> str:
    """Report a birding observation."""
    message = f"\nBird: {bird}\nCount: {count}"

report = report_observation("Western Tanager")
print(report)
