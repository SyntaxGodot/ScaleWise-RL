"""Guards that __init__ re-exports the full public surface and that the
interfaces package has no intra-repo import cycles."""

from __future__ import annotations

import importlib

import cloudrl.interfaces as iface


def test_public_names_exported() -> None:
    required = {
        "SimulatorABC",
        "ClusterState",
        "SimulatorStepResult",
        "CloudEnvABC",
        "AgentABC",
        "ActResult",
        "UpdateStats",
        "ConstraintABC",
        "ConstraintSignal",
        "WorkloadSourceABC",
        "TraceRecord",
        "BaselinePolicyABC",
        "TrainerABC",
        "TrainingConfigProtocol",
        "EvaluatorABC",
        "EvalReport",
        "ExplainerABC",
        "Explanation",
        "InferenceServiceABC",
        "PredictRequest",
        "PredictResponse",
        "ActionSpaceKind",
        "SLABudget",
        "ResourceVector",
        "MoneyPower",
        "RNG",
        "Severity",
        "SLAKind",
    }
    missing = required - set(iface.__all__)
    assert not missing, f"missing exports: {sorted(missing)}"


def test_all_names_resolve() -> None:
    for name in iface.__all__:
        assert getattr(iface, name) is not None


def test_no_intra_repo_imports_in_interfaces() -> None:
    """interfaces may import only from stdlib, numpy, torch, pydantic, and
    itself. This test is a coarse guard; CI runs a stricter AST-based check."""
    import pkgutil

    import cloudrl.interfaces as pkg

    allowed_prefixes = ("cloudrl.interfaces", "numpy", "torch", "pydantic")
    stdlib_ok = {
        "__future__",
        "abc",
        "dataclasses",
        "enum",
        "typing",
        "collections",
        "types",
        "collections.abc",
        "os",
        "sys",
        "json",
        "math",
        "time",
        "builtins",
    }
    for mod in pkgutil.iter_modules(pkg.__path__):
        m = importlib.import_module(f"cloudrl.interfaces.{mod.name}")
        for attr in vars(m).values():
            modname = getattr(attr, "__module__", None)
            if not modname or modname.startswith("_"):
                continue
            if modname.startswith(allowed_prefixes) or modname in stdlib_ok:
                continue
            raise AssertionError(f"{mod.name} imports disallowed module {modname!r}")
