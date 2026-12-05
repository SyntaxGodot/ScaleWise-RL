"""Tests for simulator engine."""

from cloudrl.simulator.engine import Simulator


def test_simulator_lifecycle() -> None:
    sim = Simulator(num_servers=5)
    state = sim.reset()

    assert state.num_nodes == 5
    assert int(state.active_nodes.sum()) == 1

    # Take a step (scale up)
    result = sim.step(1)

    assert int(result.state.active_nodes.sum()) == 2
    assert not result.done
    assert result.cost.cost_usd > 0

    # Take a step (scale down)
    result = sim.step(-1)
    assert int(result.state.active_nodes.sum()) == 1


def test_simulator_horizon() -> None:
    sim = Simulator()
    sim.reset()

    done = False
    steps = 0
    while not done:
        result = sim.step(0)
        done = result.done
        steps += 1

    assert steps == 24
