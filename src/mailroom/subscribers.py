# Read the subscriber list from a CSV file into a list of records (dicts),
# and count subscribers per group.


def read_subscribers(path: str) -> list[dict[str, str]]:
    # NEW (13.8): open the file, read all of its text, close it when the block ends.
    with open(path, encoding="utf-8") as file:
        text: str = file.read()

    # NEW: splitlines() cuts the text into lines and drops the invisible "\r\n" endings.
    lines: list[str] = text.splitlines()

    subscribers: list[dict[str, str]] = []
    is_header: bool = True

    for line in lines:
        if is_header:
            is_header = False  # the first line holds column names, not a subscriber
        else:
            # NEW: split(",") cuts one line into a list of pieces at every comma.
            parts: list[str] = line.split(",")
            subscriber: dict[str, str] = {
                "first_name": parts[0],
                "last_name": parts[1],
                "email": parts[2],
                "group": parts[3],
                "joined_on": parts[4],
                "consent": parts[5],
            }
            subscribers.append(subscriber)  # NEW: append() adds one item to the end of a list

    return subscribers


def count_by_group(subscribers: list[dict[str, str]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for subscriber in subscribers:
        group: str = subscriber["group"]
        # .get(group, 0) gives 0 the first time a group is seen, instead of a KeyError.
        counts[group] = counts.get(group, 0) + 1
    return counts


def count_consented(subscribers: list[dict[str, str]]) -> int:
    # Strict rule: only "waitlist form" counts as consent. An empty value, or one like "no",
    # does not. (A loose `if subscriber["consent"]:` would wrongly count "no" as consent.)
    consented: int = 0
    for subscriber in subscribers:
        if subscriber["consent"] == "waitlist form":
            consented += 1
    return consented
