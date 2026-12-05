"""Main training script for CloudRL.

Usage:
    uv run python scripts/train.py --config configs/training/ppo_default.yaml
"""

from __future__ import annotations

import argparse
import logging

from cloudrl.agents import DQNAgent, PPOAgent
from cloudrl.configs.loader import load_yaml_config
from cloudrl.configs.training import TrainingConfig
from cloudrl.envs import make_env
from cloudrl.logging import configure_logging, LoggingConfig, get_logger
from cloudrl.seeding import SeedManager
from cloudrl.training import Trainer

logger = get_logger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(description="Train a CloudRL agent")
    parser.add_argument("--config", type=str, required=True, help="Path to YAML config")
    parser.add_argument("--agent", type=str, default="ppo", choices=["dqn", "ppo"])
    args = parser.parse_args()

    # 1. Load config
    config: TrainingConfig = load_yaml_config(args.config, TrainingConfig)
    
    # 2. Setup Logging
    configure_logging(LoggingConfig(level="INFO"))
    logger.info(f"Starting training: {config.experiment_name}")

    # 3. Setup Determinism
    seed_manager = SeedManager(base_seed=config.seed)

    # 4. Create Environment
    env = make_env("SmallCluster-v0", seed=config.seed)
    obs_dim = env.observation_space_shape()[0]
    action_dim = 3  # Scale down, no-op, scale up

    # 5. Create Agent
    if args.agent == "dqn":
        agent = DQNAgent(obs_dim=obs_dim, action_dim=action_dim, seed=config.seed)
    else:
        agent = PPOAgent(obs_dim=obs_dim, action_dim=action_dim, seed=config.seed)

    # 6. Create Trainer and Run
    trainer = Trainer(
        env=env,
        agent=agent,
        total_steps=config.total_steps,
        batch_size=config.batch_size,
        checkpoint_interval=config.checkpoint_interval,
    )
    
    result = trainer.run()
    logger.info(f"Training complete. Best return: {result.best_eval_return}")


if __name__ == "__main__":
    main()