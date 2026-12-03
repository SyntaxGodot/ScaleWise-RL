# `cloudrl.interfaces`

**Layer:** Foundation (Phase 1). **Depends on:** stdlib, `numpy`, `torch`, `pydantic` **only**.
**Depended on by:** every other CloudRL module.

This package contains **contracts only** — abstract base classes, protocols,
value objects, and enums. It contains **no algorithmic logic**. Every other
module implements one or more of these contracts.

## Why a separate `interfaces` package?

The CloudRL repo has ~1,200 files across 20+ modules built by 8 squads. Without
a frozen contract layer, squads would race ahead and entangle imports (e.g.
`envs` importing concrete `agents.DQN`, `agents` importing concrete
`simulator.Topology`). We prevent this by making **all cross-module
dependencies point inward to `interfaces`**. CI enforces this with an
AST-based import-graph check (see `tests/interfaces/test_package_exports.py`
and the stricter `scripts/check_import_graph.py` in the `scripts` module).

## Contract map

| Contract | Implemented in | Used by |
|---|---|---|
| `SimulatorABC` | `simulator/` | `envs/`, `baselines/`, `evaluation/` |
| `CloudEnvABC` | `envs/` | `agents/`, `training/`, `evaluation/` |
| `AgentABC` | `agents/` | `training/`, `evaluation/`, `serving/`, `explainability/` |
| `ConstraintABC` | `constraints/` | `training/` |
| `WorkloadSourceABC` | `workloads/` | `simulator/`, `evaluation/` |
| `BaselinePolicyABC` | `baselines/` | `evaluation/` |
| `TrainerABC` | `training/` | `scripts/`, CI |
| `EvaluatorABC` | `evaluation/` | `scripts/`, CI, dashboard |
| `ExplainerABC` | `explainability/` | `serving/`, dashboard |
| `InferenceServiceABC` | `serving/` | API gateway, dashboards |

## Value-object invariants (enforced in `__post_init__`)

* `SLABudget.p95_latency_ms > 0`, `0 <= availability <= 1`.
* `ResourceVector.*  >= 0`.
* `MoneyPower.{cost_usd,energy_wh} >= 0`.
* `ClusterState.utilization` shape `(N,3)`; `queue_depth`, `throughput_rps`,
  `active_nodes` shape `(N,)`; `availability ∈ [0,1]`.
* `ConstraintSignal.penalty` finite; every multiplier `>= 0`; severity ∈ [0,3].
* `TraceRecord.arrival_time >= 0`, `duration >= 0`.
* `EvalReport.n_episodes > 0`, `mean_return` finite, probabilities in `[0,1]`.
* `PredictRequest.observation` 1-D and `float32`.

These checks are cheap (executed once per object) and fail *loudly* at the
boundary, which is exactly what you want for a 40-developer repo.

## Reward / cost separation (important for constrained RL)

`CloudEnvABC.step` returns `(obs, reward, terminated, truncated, info)` where
`info["cost"]` is a `Mapping[str, float]` of per-constraint costs. This is the
**single most important design decision** in the interface layer: it lets
`constraints/Lagrangian`, `constraints/CPO`, and `constraints/shielding` all
coexist without the environment needing to know which is in use. The trainer
composes `reward - constraint.penalty` at update time.

## Anti-patterns (rejected in review)

* Importing `gymnasium`, `stable_baselines3`, `ray`, `simpy`, `fastapi` inside
  `interfaces/`. Use structural typing (`Protocol`) or accept the observation
  as a raw `np.ndarray` and let the adapter live in `envs/`.
* Adding methods to an ABC that are not used by at least two modules.
* Any `__init__` with side effects. Interfaces must be importable on any OS
  without GPUs, databases, or the network.

## Adding a new contract

1. Add a new file `interfaces/<domain>.py` with an ABC/Protocol.
2. Add a matching `tests/interfaces/test_<domain>.py`.
3. Export from `__init__.py` (add to `__all__`).
4. Update the contract map above.
5. Open a PR tagged `interfaces-change` — requires approval from the
   **Principal Architect** and the owning squad lead. Interfaces are
   semver-protected: additive changes only within a minor version.