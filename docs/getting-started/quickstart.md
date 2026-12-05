# Quickstart

## Train an Agent

Run the training script with a configuration file:

```bash
uv run python scripts/train.py --config configs/train_ppo.yaml --agent ppo
```

## Serve Predictions

Start the FastAPI inference server:

```bash
uv run python scripts/serve.py
```

## Run Tests

```bash
uv run pytest tests/ -q
```
