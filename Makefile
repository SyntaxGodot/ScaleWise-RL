.PHONY: install test lint format type-check train serve up down build clean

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

train:
	uv run python scripts/train.py --config configs/training/ppo_default.yaml

serve:
	uv run python scripts/serve.py

up:
	docker-compose up -d --build

down:
	docker-compose down

build:
	docker build -t cloudrl-api:latest -f infra/docker/Dockerfile.serve .

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +