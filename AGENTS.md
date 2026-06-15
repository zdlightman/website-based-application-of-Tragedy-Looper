# AGENTS.md

## Cursor Cloud specific instructions

### Project overview
Single Python Flask web app ("Tragedy Looper", a time-loop deduction game). No monorepo, no Docker, no external services. Frontend is server-rendered Jinja2 + Bootstrap/Font Awesome via CDN. Data is a file-based SQLite DB (`tragedy_looper.db`) accessed in-process via SQLAlchemy — there is no separate DB server.

### Environment
Dependencies are installed into a local virtualenv at `venv/` (gitignored) by the startup update script. Use the venv interpreter directly: `./venv/bin/python` / `./venv/bin/pip`. The system `python3` does NOT have the project deps. `pytest` is installed into the venv on top of `requirements.txt` (it is not in `requirements.txt`).

### Run / lint / test / build
- Run dev server: `./venv/bin/python run.py` → serves on `http://0.0.0.0:5000` with `debug=True` (auto-reload). Must be run from the repo root (DB path is relative to CWD).
- Tests: `./venv/bin/python -m pytest tests/` — see caveat below.
- Lint: no linter is configured in this repo (no flake8/ruff/black config).
- Build: none (no build step; not a JS project).

### Known pre-existing issues (NOT environment problems — do not "fix" while setting up env)
- `tests/test_app.py` is partly out of sync with the code. 2 tests pass (`test_home_page`, `test_health_check`); 3 fail because they call old route paths (`/api/game-state`, `/api/action`, `/api/loop-reset`) while the real routes are `/api/game/state`, `/api/game/action`, `/api/game/reset`.
- `POST /api/game/action` and `POST /api/game/reset` raise errors from `app/routes.py` calling engine methods/attributes that don't line up with `TragedyLooperGameEngine` (e.g. `action_cards`). `POST /api/game/start` and `GET /api/game/state` work. The browser game UI works end-to-end.
