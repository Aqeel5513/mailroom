from mailroom.subscribers import count_by_group, count_consented, read_subscribers


def main() -> None:
    subscribers: list[dict[str, str]] = read_subscribers("data/subscribers.csv")
    counts: dict[str, int] = count_by_group(subscribers)

    print(f"Subscribers: {len(subscribers)}")  # NEW: f-string puts a value inside text
    print(f"Gave consent: {count_consented(subscribers)}")
    for group in sorted(counts):  # sorted() on a dict gives its keys in A-Z order
        print(f"{group}: {counts[group]}")
