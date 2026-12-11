# Contributing to sensorsim

Thank you for your interest in contributing to `sensorsim`!

## Development Setup

1. Clone the repository and create a virtual environment with Python 3.11+:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # or .venv\Scripts\activate on Windows
   pip install -e ".[dev]"
   ```

2. Run linting, type checking, and tests before submitting changes:
   ```bash
   ruff check src tests examples
   mypy src
   pytest tests
   python examples/demo_robot_avoidance.py
   ```

## Guidelines

- Follow strict type annotations (`mypy --strict` must pass on `src`).
- Keep the core library free of mandatory third-party runtime dependencies.
- Add unit tests in `tests/` for any new sensor types, environment primitives, or fault models.
- Keep docstrings concise and accurate.
