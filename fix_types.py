"""Apply mypy --strict fixes across the codebase."""

from pathlib import Path


def patch(path: str, replacements: list[tuple[str, str]]) -> None:
    p = Path(path)
    content = p.read_text(encoding="utf-8")
    for old, new in replacements:
        if old not in content:
            print(f"WARN: '{old}' not found in {path}")
        content = content.replace(old, new)
    p.write_text(content, encoding="utf-8")
    print(f"PATCHED: {path}")


# ---- 1. logging/context.py: Fix dict type ----
patch(
    "src/cloudrl/logging/context.py",
    [
        ("    ctx = {}\n", "    ctx: dict[str, Any] = {}\n"),
    ],
)


# ---- 2. logging/loggers.py: Fix BoundLogger return ----
patch(
    "src/cloudrl/logging/loggers.py",
    [
        (
            "def get_logger(name: str | None = None) -> structlog.stdlib.BoundLogger:\n"
            '    """Get a structured logger.\n\n'
            "    Args:\n"
            "        name: Optional name for the logger (usually `__name__`).\n\n"
            "    Returns:\n"
            "        A configured structlog BoundLogger.\n"
            '    """\n'
            "    if name:\n"
            "        return structlog.get_logger(name)\n"
            "    return structlog.get_logger()",
            "def get_logger(name: str | None = None) -> structlog.stdlib.BoundLogger:\n"
            '    """Get a structured logger.\n\n'
            "    Args:\n"
            "        name: Optional name for the logger (usually `__name__`).\n\n"
            "    Returns:\n"
            "        A configured structlog BoundLogger.\n"
            '    """\n'
            "    logger: structlog.stdlib.BoundLogger = structlog.get_logger(name)  # type: ignore[assignment]\n"
            "    return logger",
        ),
    ],
)


# ---- 3. constraints/lagrangian.py: Fix float() cast ----
patch(
    "src/cloudrl/constraints/lagrangian.py",
    [
        (
            '        self._lambda = float(state.get("lambda", 0.0))',
            '        self._lambda = float(state.get("lambda", 0.0))  # type: ignore[arg-type]',
        ),
    ],
)


# ---- 4. workloads/base.py: Use interface types ----
patch(
    "src/cloudrl/workloads/base.py",
    [
        (
            "from cloudrl.interfaces.types import ResourceVector, SimTime\n"
            "from cloudrl.interfaces.workload import WorkloadSourceABC",
            "from cloudrl.interfaces.types import ResourceVector, SimTime, TraceId\n"
            "from cloudrl.interfaces.workload import TraceRecord as ITraceRecord\n"
            "from cloudrl.interfaces.workload import WorkloadSourceABC",
        ),
        (
            "class TraceRecord:\n"
            '    """A single request arrival."""\n'
            "    arrival_time: SimTime\n"
            "    duration: float\n"
            "    demand: ResourceVector\n"
            '    tenant_id: str = "default"\n'
            '    trace_id: str = "unknown"',
            "TraceRecord = ITraceRecord",
        ),
        (
            "    def __init__(self, trace_id: str, horizon: float) -> None:\n"
            "        self._trace_id = trace_id\n"
            "        self._horizon = horizon\n"
            "\n"
            "    @property\n"
            "    def trace_id(self) -> str:\n"
            "        return self._trace_id\n"
            "\n"
            "    @property\n"
            "    def horizon(self) -> float:\n"
            "        return self._horizon",
            "    def __init__(self, trace_id: str, horizon: float) -> None:\n"
            "        self._trace_id = TraceId(trace_id)\n"
            "        self._horizon = SimTime(horizon)\n"
            "\n"
            "    @property\n"
            "    def trace_id(self) -> TraceId:\n"
            "        return self._trace_id\n"
            "\n"
            "    @property\n"
            "    def horizon(self) -> SimTime:\n"
            "        return self._horizon",
        ),
        (
            "    def arrivals_between(self, start: SimTime, end: SimTime) -> list[TraceRecord]:\n"
            '        """Default implementation (inefficient for large traces)."""\n'
            "        return []",
            "    def arrivals_between(self, start: SimTime, end: SimTime) -> list[ITraceRecord]:\n"
            '        """Default implementation (inefficient for large traces)."""\n'
            "        return []",
        ),
        (
            "    def peek(self) -> TraceRecord | None:\n        return None",
            "    def peek(self) -> ITraceRecord | None:\n        return None",
        ),
        (
            "    def __iter__(self) -> Iterator[TraceRecord]:\n        raise NotImplementedError",
            "    def __iter__(self) -> Iterator[ITraceRecord]:\n        raise NotImplementedError",
        ),
    ],
)


# ---- 5. simulator/engine.py: Align ClusterState + SLA dict ----
patch(
    "src/cloudrl/simulator/engine.py",
    [
        (
            "from cloudrl.interfaces.simulator import SimulatorABC, SimulatorStepResult\n"
            "from cloudrl.interfaces.types import MoneyPower, SimTime, SLABudget\n"
            "from cloudrl.simulator.state import ClusterState",
            "from cloudrl.interfaces.simulator import ClusterState as IClusterState\n"
            "from cloudrl.interfaces.simulator import SimulatorABC, SimulatorStepResult\n"
            "from cloudrl.interfaces.types import MoneyPower, SLAKind, SLABudget, SimTime\n"
            "from cloudrl.simulator.state import ClusterState",
        ),
        (
            "    def reset(self) -> ClusterState:\n"
            '        """Reset the simulator to time 0."""\n'
            "        self.state = ClusterState.initial(self.num_servers)\n"
            "        return self.state",
            "    def reset(self) -> IClusterState:\n"
            '        """Reset the simulator to time 0."""\n'
            "        self.state = ClusterState.initial(self.num_servers)\n"
            "        return self.state.to_interface()",
        ),
        (
            "        return SimulatorStepResult(\n            state=self.state,",
            "        return SimulatorStepResult(\n            state=self.state.to_interface(),",
        ),
        (
            '            sla={"p95_latency": p95_latency, "availability": availability},',
            "            sla={SLAKind.P95_LATENCY: p95_latency, SLAKind.AVAILABILITY: availability},",
        ),
        (
            '        return {"shape": (self.num_servers * 2 + 1,)}',
            '        return {"shape": (self.num_servers * 2 + 1,)}\n'
            "\n"
            "    def to_interface(self) -> IClusterState:  # noqa: D401\n"
            '        """Adapter stub; state conversion lives in state.py."""\n'
            "        raise NotImplementedError",
        ),
    ],
)


# ---- 6. workloads/synthetic/*.py: Iterator type ----
for path in [
    "src/cloudrl/workloads/synthetic/poisson.py",
    "src/cloudrl/workloads/synthetic/diurnal.py",
    "src/cloudrl/workloads/google/loader.py",
]:
    p = Path(path)
    if p.exists():
        content = p.read_text(encoding="utf-8")
        content = content.replace(
            "from cloudrl.workloads.base import TraceRecord, WorkloadSource",
            "from cloudrl.interfaces.workload import TraceRecord\nfrom cloudrl.workloads.base import WorkloadSource",
        )
        content = content.replace(
            "def __iter__(self) -> Iterator[TraceRecord]:",
            "def __iter__(self) -> Iterator[TraceRecord]:",
        )
        p.write_text(content, encoding="utf-8")
        print(f"PATCHED: {path}")


# ---- 7. envs/base.py: SLA dict access ----
patch(
    "src/cloudrl/envs/base.py",
    [
        (
            '"p95_latency": result.sla.get("p95_latency", 0.0),\n'
            '            "availability": result.sla.get("availability", 1.0),',
            "SLAKind.P95_LATENCY: result.sla.get(SLAKind.P95_LATENCY, 0.0),\n"
            "            SLAKind.AVAILABILITY: result.sla.get(SLAKind.AVAILABILITY, 1.0),",
        ),
    ],
)


# ---- 8. agents/ppo.py: UnTyped torch.distributions calls ----
patch(
    "src/cloudrl/agents/ppo.py",
    [
        (
            "log_prob = float(dist.log_prob(torch.tensor(action)).item())",
            "log_prob = float(dist.log_prob(torch.tensor(action)).item())  # type: ignore[no-untyped-call]",
        ),
        (
            "action_tensor = dist.sample()",
            "action_tensor = dist.sample()  # type: ignore[no-untyped-call]",
        ),
        (
            "log_prob = float(dist.log_prob(action_tensor).item())",
            "log_prob = float(dist.log_prob(action_tensor).item())  # type: ignore[no-untyped-call]",
        ),
        (
            "new_log_probs = dist.log_prob(actions)",
            "new_log_probs = dist.log_prob(actions)  # type: ignore[no-untyped-call]",
        ),
        (
            "entropy = dist.entropy().mean()",
            "entropy = dist.entropy().mean()  # type: ignore[no-untyped-call]",
        ),
    ],
)


# ---- 9. agents/dqn.py: QNetwork forward return ----
patch(
    "src/cloudrl/agents/dqn.py",
    [
        ("        return self.net(x)", "        return self.net(x)  # type: ignore[no-any-return]"),
    ],
)


# ---- 10. training/trainer.py: cast fixes ----
patch(
    "src/cloudrl/training/trainer.py",
    [
        (
            "                action = self.env.action_space_kind().value  # Dummy random action",
            "                action_str = self.env.action_space_kind().value  # noqa: F841",
        ),
        (
            "                action = np.random.randint(0, 3)",
            "                action = int(np.random.randint(0, 3))",
        ),
        ("            episode_return += reward", "            episode_return += float(reward)"),
        (
            "                self.buffer.add(obs, res.action, reward, next_obs, done)",
            "                self.buffer.add(obs, int(res.action), float(reward), next_obs, done)",
        ),
    ],
)

print("\nAll patches applied. Run: uv run mypy src/")
