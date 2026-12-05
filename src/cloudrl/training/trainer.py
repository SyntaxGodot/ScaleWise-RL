"""Training loop manager."""

from __future__ import annotations

import logging
from typing import Any

import numpy as np

from cloudrl.interfaces.agent import AgentABC, UpdateStats
from cloudrl.interfaces.environment import CloudEnvABC
from cloudrl.interfaces.trainer import TrainerABC, TrainResult
from cloudrl.training.buffer import ReplayBuffer

logger = logging.getLogger(__name__)


class Trainer(TrainerABC):
    """Standard training loop for single-agent RL."""

    def __init__(
        self,
        env: CloudEnvABC,
        agent: AgentABC,
        total_steps: int = 1000,
        batch_size: int = 32,
        learning_starts: int = 100,
        update_freq: int = 1,
        checkpoint_interval: int = 500,
    ) -> None:
        """Initialize the trainer.
        
        Args:
            env: The environment.
            agent: The RL agent.
            total_steps: Total environment steps to run.
            batch_size: Batch size for updates.
            learning_starts: Number of random steps before training begins.
            update_freq: How often to update (e.g., every 1 step).
            checkpoint_interval: How often to save a checkpoint (not implemented yet).
        """
        self.env = env
        self._agent = agent
        self.total_steps = total_steps
        self.batch_size = batch_size
        self.learning_starts = learning_starts
        self.update_freq = update_freq
        self.checkpoint_interval = checkpoint_interval
        
        self._is_off_policy = "dqn" in str(agent.agent_id).lower()
        
        # If off-policy (DQN), use a replay buffer
        self.buffer = None
        if self._is_off_policy:
            obs_dim = env.observation_space_shape()[0]
            self.buffer = ReplayBuffer(capacity=10000, obs_dim=obs_dim)

        self.global_step = 0
        self.episode_count = 0

    def setup(self) -> None:
        """Setup logger and models."""
        logger.info(f"Setting up trainer for agent {self.agent.agent_id}")
        logger.info(f"Environment: {self.env.unwrapped_simulator_id}")

    def run(self) -> TrainResult:
        """Run the full training loop."""
        self.setup()
        
        obs, info = self.env.reset()
        episode_return = 0.0
        best_return = -float("inf")
        
        for step in range(self.total_steps):
            # 1. Select Action (Random for first `learning_starts` steps)
            if step < self.learning_starts:
                action_str = self.env.action_space_kind().value  # noqa: F841
                # Note: In a real impl, use env.action_space.sample()
                action = int(np.random.randint(0, 3))
                res = type("Act", (), {"action": action})()
            else:
                res = self.agent.act(obs, deterministic=False)
                
            # 2. Step Environment
            next_obs, reward, terminated, truncated, info = self.env.step(res.action)
            done = terminated or truncated
            episode_return += float(reward)
            
            # 3. Store in Buffer (Off-policy only)
            if self._is_off_policy and self.buffer is not None:
                self.buffer.add(obs, int(res.action), float(reward), next_obs, done)
                
            obs = next_obs
            
            # 4. Update Agent
            if step >= self.learning_starts and step % self.update_freq == 0:
                if self._is_off_policy and self.buffer is not None and len(self.buffer) >= self.batch_size:
                    batch = self.buffer.sample(self.batch_size)
                    stats = self.agent.update(batch)
                    if step % 100 == 0:
                        logger.info(f"Step {step} | Update Loss: {stats.value_loss:.4f}")
            
            # 5. Handle Episode End
            if done:
                self.episode_count += 1
                best_return = max(best_return, episode_return)
                logger.info(f"Episode {self.episode_count} finished | Return: {episode_return:.2f}")
                obs, info = self.env.reset()
                episode_return = 0.0
                
            self.global_step += 1

        return TrainResult(
            total_steps=self.total_steps,
            total_episodes=self.episode_count,
            best_eval_return=best_return,
            final_agent_state_path="checkpoints/final.pt",
        )

    def step(self) -> UpdateStats | None:
        """Required by ABC, but `run()` handles the loop."""
        return None

    def save_checkpoint(self, path: str) -> None:
        """Save agent state."""
        # Real implementation would use torch.save()
        logger.info(f"Saving checkpoint to {path}")

    def load_checkpoint(self, path: str) -> None:
        """Load agent state."""
        logger.info(f"Loading checkpoint from {path}")

    @property
    def agent(self) -> AgentABC:
        return self._agent

    @agent.setter
    def agent(self, value: AgentABC) -> None:
        self._agent = value