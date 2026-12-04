"""Tests for the Trainer loop."""

from cloudrl.agents.dqn import DQNAgent
from cloudrl.envs.base import CloudEnv
from cloudrl.training.trainer import Trainer


def test_trainer_run() -> None:
    env = CloudEnv(num_servers=5, max_steps=5)
    agent = DQNAgent(obs_dim=11, action_dim=3)
    
    trainer = Trainer(
        env=env, 
        agent=agent, 
        total_steps=10, 
        learning_starts=5, 
        batch_size=2
    )
    
    result = trainer.run()
    assert result.total_steps == 10
    assert result.total_episodes > 0