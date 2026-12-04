.PHONY: install test lint format type-check up down build clean

install:
	uv sync

test:
	uv run pytest tests/ -q

lint:
	uv run ruff check .

format:
	uv run ruff format .

type-check:
	uv run mypy src/

up:
	cd infra/compose && docker-compose up -d --build

down:
	cd infra/compose && docker-compose down

build:
	docker build -t cloudrl-api:latest -f infra/docker/Dockerfile.serve .

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name "*.egg-info" -exec rm -rf {} +