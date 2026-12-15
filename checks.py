# Checks written BEFORE the code. The expected numbers come from notes/predictions.md.
# Run from the project folder:  uv run python checks.py

# NEW (ahead of the course): import brings functions in from another file (a module).
from mailroom.subscribers import count_by_group, count_consented, read_subscribers

subscribers: list[dict[str, str]] = read_subscribers("data/subscribers.csv")
counts: dict[str, int] = count_by_group(subscribers)

# NEW: len() gives how many items a list or dict holds.
assert len(subscribers) == 24, "total subscribers should be 24"
assert counts["daily-drinkers"] == 8, "daily-drinkers should be 8"
assert counts["gift-buyers"] == 8, "gift-buyers should be 8"
assert counts["tea-curious"] == 8, "tea-curious should be 8"
assert len(counts) == 3, "there should be exactly 3 groups"
assert count_consented(subscribers) == 24, "24 subscribers should have consent"

print("All checks passed")
