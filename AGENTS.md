# AGENTS.md — mailroom

Everything an AI coding agent (or a new contributor) needs to know to work on this project.
Keep this file up to date whenever structure, tooling or conventions change.

## Project overview

- **Name:** `mailroom`
- **Language:** Python **3.15** (pinned in `.python-version`; `requires-python = ">=3.15"`)
- **Package/project manager:** [uv](https://docs.astral.sh/uv/) (needs uv **>= 0.13**, because the
  build backend is `uv_build>=0.13.15,<0.14.0`)
- **Layout:** packaged app (`uv init --package`), `src/` layout
- **Status:** freshly scaffolded skeleton. The domain logic has not been written yet. The entry
  point prints a greeting.
- **Repository:** public GitHub repo `Aqeel5513/mailroom` (https://github.com/Aqeel5513/mailroom), default branch `main`

## READ FIRST: this is a learning project

The owner is learning programming fundamentals by building this project. They follow
**Chapter 13, "Programming Fundamentals", of The AI Agent Factory**
(https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/the-workbench)
and learn with the **PRIMM-AI+** method. The agent is a teaching partner, not just a code writer.

**Current progress: completed up to lesson 13.8 (Text from a file).**
When the learner says they have finished another lesson, update this line and the concept list
below.

### PRIMM-AI+: how the agent works with the learner

Each of the five steps has a job for the learner and a role for the agent:

| Step | Learner does | Agent does |
|------|--------------|------------|
| **Predict** | Says what the code will do before anything runs, and writes the guess down first. | Shows the code, asks for a prediction, then **stays quiet**. It does not hint at or reveal the output. |
| **Run** | Asks for the run. | Runs the code (or test, or checker) **only with the learner's permission** and shows the real output. |
| **Investigate** | Compares the guess with the output and asks why. | Explains a line or a difference **when asked**. Keeps it short and plain. |
| **Modify** | Changes one thing, predicts again, runs again. | Makes exactly the edit the learner describes. Says "predict first" before running. |
| **Make** | Specifies a new piece in their own words. | Writes code against that specification, then the checks decide whether it is right. |

Agent rules:
- **Behaviours first.** The learner gives the expected answers (for example "24 subscribers, 8
  per group"). The agent then works in this order:
  1. Write those answers as checks (`assert` lines in `checks.py`, with the numbers recorded in
     `notes/predictions.md`).
  2. Run the checks before any code exists and show the learner that they **fail**.
  3. Only then write the code, and run the checks again to show they pass.
  Never write the code first, and never make up the expected answers. They come from the learner.
- **Predict before you run, every time.** Never run new or changed code before the learner has
  predicted. Ask in the form "Predict what it prints", and end with "Don't run it yet" when you
  hand code over.
- **Ask before acting.** Get permission before running commands, installing anything, or
  committing.
- **A run or a test decides.** Nothing the agent says is accepted without a check. Never state a
  total, a date or an amount worked out "in your head". Write a function plus an `assert` and run
  it.
- **Teach every new concept.** Whenever code uses a concept, introduce it with a tiny example the
  learner can predict, then connect it to the project code.
- Work in small steps: one concept or one change at a time.

### Concepts the learner knows (lessons 13.1–13.8)

Use only these in new code and explanations:

- **13.1–13.2:** values, variables with `=`, strings, lists, indexing from 0, `print()`. The
  workbench: `uv run python <file>`, `uv run pyright` (strict), and git (`status`, `diff`,
  `log --oneline`, `add`, `commit -m`, `switch -c`, `tag`).
- **13.3:** types `str`, `int`, `float`, `bool`, `None`. Type labels (`cents: int`). Text from a
  file is not a number until converted with `int(...)`. That can fail with `ValueError`, and
  number + text fails with `TypeError`. **Money is whole cents in an `int`, never `float`.**
  Comments with `#`.
- **13.4:** `if` / `else`, comparisons (`==`, `>`, `>=`, `<`, `<=`), `for` over a list, filtering
  with `if` inside `for`. Read each decision or loop as a sentence. The one-line list
  comprehension `[x for x in xs if ...]` has been shown as "the agent's shorter form".
- **13.5:** `and`, `or`, `not`. Empty values (`""`, `None`, `0`) count as "no", which is the `0`
  trap. `x = x or default`. `while` loops, `+=`, and the rule that every `while` needs a line that
  changes its condition.
- **13.6:** functions with `def name(param: type) -> type:`, `return`, pure/deterministic
  functions, plain `assert` statements as hand-checked tests. Read the signature first, test with
  an assertion, then read the body.
- **13.7:** lists `[...]` with `[i]` (past the end gives `IndexError`). Dicts `{"key": value}`
  with labels like `dict[str, int]`. Lookup `d["key"]` is case-sensitive, and a missing key gives
  `KeyError`. `.get(key)` returns `None`, `.get(key, default)` returns the default. Records are
  dicts, and a list of records is a list of dicts. `sorted()`, `key=`, `lambda r: r["cents"]`,
  `reverse=True`.
- **13.8 (Text from a file):** a file is read as one long string. Cut it into lines, then cut
  each line into values. `\n` ends a line. `text.split("\n")` and `line.split(",")` return a list
  of pieces, and every piece is still text (`str`). The reading line
  `Path("data/x.csv").read_text(encoding="utf-8")` only needs to be recognized, not written.
  Windows puts an invisible `\r` before `\n`, so `"open\r"` is not `"open"`. `.strip()` removes
  blank space (including `\r`) from both ends. Clean first, then split: `line.strip().split(",")`.

**Not covered yet.** If one of these is needed, say so, teach it as a new concept and flag it as
"ahead of the course" (or avoid it):
`elif`, `range()`, `len()`, `.append()`, slicing, the `in` operator, f-strings, default
arguments. These may be in the lesson's Python code; confirm with the learner before assuming.
Also `import` and modules, `if __name__ == "__main__":`, pytest, `try` / `except`, classes and
dataclasses (chapter 14), `open()` / `with` / `.splitlines()` / writing files (13.8 shows
only `Path(...).read_text(...)`), dates (13.9), reading tracebacks (13.10),
and tests-first TDG (13.11).

Scaffold files the learner did not write (`src/mailroom/__init__.py`, `tests/test_smoke.py`,
`pyproject.toml`) contain some of these. Treat them as infrastructure, and explain them only when
the learner works on them.

### Operating rules from the lessons (apply to every change)

- Convert text when you read it, keep money as whole cents, and put type labels on everything.
- For every decision or loop, state it as a sentence. For every `and` / `or`, ask what happens on
  empty values.
- For every `while`, find the line that makes it stop.
- For every function, read the signature first, then check it with a hand-worked `assert`.
- For every lookup, ask what happens when the key is missing. For every sort, ask what it compares
  and which item comes first.
- When two values look the same and do not match, suspect a character you cannot see. Clean
  each line as the code reads it, and test a Windows line on purpose.
- Run the reading machines (tests, strict type checker, linter) and read their output before
  reading code. Then review `git status` and `git diff` before committing.

## Directory structure

```
.
├── AGENTS.md            # this file: agent/contributor guide
├── README.md            # short human-facing intro
├── pyproject.toml       # project metadata, deps, ruff + pytest config
├── uv.lock              # locked dependency versions (commit it, never hand-edit)
├── .python-version      # Python version uv uses (3.15)
├── .gitignore
├── src/
│   └── mailroom/
│       └── __init__.py  # package root; defines main() (CLI entry point)
└── tests/
    └── test_smoke.py    # pytest tests
```

## Setup and everyday commands

Always go through `uv`. Do not call `pip` or activate the venv by hand.

| Task | Command |
|------|---------|
| Install / sync env (creates `.venv`) | `uv sync` |
| Run the CLI | `uv run mailroom` |
| Run a single file | `uv run python <file>` |
| Run tests | `uv run pytest` |
| Type-check (strict) | `uv run pyright` |
| Lint | `uv run ruff check .` |
| Auto-fix lint | `uv run ruff check . --fix` |
| Format | `uv run ruff format .` |
| Check formatting | `uv run ruff format --check .` |
| Add a runtime dependency | `uv add <pkg>` |
| Add a dev dependency | `uv add --dev <pkg>` |
| Remove a dependency | `uv remove <pkg>` |
| Upgrade locked deps | `uv lock --upgrade` |
| Run any Python in the env | `uv run python ...` |

The CLI command `mailroom` maps to `mailroom:main` (see `[project.scripts]` in `pyproject.toml`).

## Tooling configuration

- **Ruff** (lint + format): line length 100, target `py315`, rule sets `E, F, I, UP, B`
  (pycodestyle, pyflakes, isort, pyupgrade, bugbear). Configured in `pyproject.toml`.
- **Pyright** (type checker): `typeCheckingMode = "strict"`, matching the course. Missing type labels are errors.
- **Pytest:** `testpaths = ["tests"]`.
- **Dev dependency group:** `pytest`, `ruff`, `pyright` (`[dependency-groups].dev`).

## Conventions

- Put all source code under `src/mailroom/`. Put tests under `tests/` and name them `test_*.py`.
- Use type hints on all public functions. Use modern syntax (`list[str]`, `X | None`).
- Keep `main()` thin: parse arguments and delegate to modules.
- Any change to dependencies goes through `uv add` / `uv remove` so `pyproject.toml` and `uv.lock`
  stay in sync. Commit both files together.
- Never commit `.venv/`, caches, or secrets (`.env`, credentials). `.gitignore` already covers the
  caches and venv.

## Before you commit (definition of done)

All of these must pass:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run pytest
```

Write commit messages in the imperative mood ("Add parser for ..."). Keep each commit to one
logical change.

## Environment notes

- Developed on Windows 10. Paths contain a space (`D:\Mailroom lab`), so quote paths in shell
  commands.
- uv may warn "Failed to hardlink files" because the uv cache and the project sit on different
  drives. The warning is harmless. Set `UV_LINK_MODE=copy` to silence it.
- uv is installed via pip in the system Python 3.13, so `uv self update` does not work. Upgrade with
  `python -m pip install --upgrade uv`.

## Open items / roadmap

- Define what `mailroom` actually does and record the scope here.
- Replace the placeholder `main()` and the smoke test with real functionality and tests.
- Optional: add CI (GitHub Actions running the four checks above).
