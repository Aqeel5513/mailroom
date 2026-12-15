# Predictions

Numbers decided **before** any Mailroom code was written. They are the first checks.

## Subscribers in `data/subscribers.csv`

The first line is the header (column names), so it is not a subscriber.

| What | Expected |
|------|----------|
| Total subscribers | **24** |
| `daily-drinkers` | **8** |
| `gift-buyers` | **8** |
| `tea-curious` | **8** |
| Number of groups | **3** |

Check: 8 + 8 + 8 = 24, so every subscriber is in exactly one group.

How they were counted: a command outside Mailroom (`awk`) counted the lines after the header
and grouped them by the `group` column. Open the file and count by hand to confirm them yourself.

## Consent

| What | Expected |
|------|----------|
| Subscribers who gave consent | **24** |

Rule (decided before the code): a subscriber gave consent only if their `consent` column says
exactly `waitlist form`, the one source we trust today. "Not empty" is too loose, because a value
like `no` would count as consent. All 24 rows say `waitlist form`, so the expected number is 24.

## My prompt

> Mailroom must read my subscribers before it can do anything.
>
> Make the command `uv run mailroom` read `data/subscribers.csv` and print exactly this, with the
> groups in alphabetical order:
>
> ```
> Subscribers: 24
> Gave consent: 24
> daily-drinkers: 8
> gift-buyers: 8
> tea-curious: 8
> ```
>
> Write the checks **before** the code, in `checks.py`, as plain `assert` lines with these
> expected numbers:
>
> - total subscribers is 24
> - `daily-drinkers` is 8, `gift-buyers` is 8, `tea-curious` is 8
> - there are exactly 3 groups
> - 24 subscribers gave consent (consent is exactly `waitlist form`)
>
> Run `uv run python checks.py` first and show me that it fails, because the code does not exist
> yet. Then write the code: one function that reads the file into a list of records (dicts), and
> one function that counts subscribers per group into a `dict[str, int]`. Use type labels on
> everything. Then run the checks again, run the command, and run ruff, pyright (strict) and
> pytest. Show me the output of each.
