# Contributing to CloudRL

We love your input! We want to make contributing to this project as easy and transparent as possible.

## Development Setup

1. Install [uv](https://github.com/astral-sh/uv).
2. Clone the repo and run `uv sync`.
3. Run the tests: `uv run pytest tests/ -q`.

## Pull Request Process

1. Ensure any install or build dependencies are removed before the end of the layer when doing a build.
2. Update the README.md with details of changes to the interface, this includes new environment variables, exposed ports, useful file locations and container parameters.
3. Increase the version numbers in any examples files and the README.md to the new version that this Pull Request would represent.
4. You may merge the Pull Request in once you have the sign-off of two other developers, or if you do not have permission to do that, you may request the second reviewer to merge it for you.

## Coding Standards

- We use `ruff` for linting and formatting.
- We use `mypy --strict` for type checking.
- All new features must include unit tests and achieve >= 85% coverage.
- Write Google-style docstrings for all public classes and functions.