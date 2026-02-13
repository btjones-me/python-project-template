# Repository Guidelines

## Project Structure & Module Organization
- `{{ cookiecutter.package_name }}/` holds the application code. The shipped `dashboard.py` is an optional Streamlit example, not a required app type.
- `config.py` centralizes runtime settings and `logger.py` configures Loguru logging.
- `tests/` mirrors the package and provides pytest suites; add new tests alongside the module under test.
- Shared assets and configuration live at the repo root (`pyproject.toml`, `.env.example`, `Makefile`). Copy `.env.example` to `.env` before running the dashboard.
- Logs are written to `logs/app.log`; the `logs/` directory is tracked via `.gitkeep`.

## Build, Test, and Development Commands
- `make setup` runs `uv sync --extra dev` and seeds `.env`; use it when onboarding or resetting dependencies.
- `make dashboard` launches the optional Streamlit example via `uv run streamlit run {{ cookiecutter.package_name }}/dashboard.py`.
- `make test`, `make lint`, and `make format` wrap pytest with coverage, Ruff lint, and Ruff formatter respectively.
- `make clean` purges caches such as `.pytest_cache` and `.ruff_cache`.

## Coding Style & Naming Conventions
- Target Python {{ cookiecutter.python_version }}+ and keep line length <=120 characters (Ruff enforces this from `pyproject.toml`).
- Prefer modular, testable code with small focused modules; avoid monolithic scripts.
- Use `pathlib` instead of `os.path`.
- If you need project-root discovery, add a `here()` helper (not included by default) in a `utils.py` module that resolves the git root.
- Use snake_case for functions and variables, PascalCase for classes, and keep Streamlit page identifiers descriptive (for example, `render_financial_overview()`).
- Use Loguru for logging (prefer it over the standard `logging` module).
- Use `uv` for environment and package management.
- Run `make format` before committing; Ruff handles both formatting and import sorting.

## Testing Guidelines
- Tests live in `tests/` and follow pytest's `test_*.py` pattern; name test functions `test_<behavior>`.
- Ensure new features include coverage via `pytest --cov={{ cookiecutter.package_name }} --cov-report=term-missing` (run `make test`).
- Mock external services and environment variables via `monkeypatch` to keep the suite fast and deterministic.
- Doctests are acceptable when they add clarity, but keep the main suite in pytest.

## Configuration & Secrets
- Never commit `.env`; rely on `.env.example` for defaults and document new keys there.
- When adding settings, load via `dotenv` in `config.py` and thread them into `dashboard.py` through constructor parameters to simplify testing.
