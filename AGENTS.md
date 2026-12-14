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
- **Repository:** GitHub `Aqeel5513/mailroom`, default branch `main`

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
| Run tests | `uv run pytest` |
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
- **Pytest:** `testpaths = ["tests"]`.
- **Dev dependency group:** `pytest`, `ruff` (`[dependency-groups].dev`).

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
- Optional: add CI (GitHub Actions running the three checks above).
