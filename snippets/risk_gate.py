"""Illustrative fail-closed gate; synthetic inputs, no broker connection."""
from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str


def risk_gate(*, data_ready: bool, paused: bool,
              projected_exposure: float | None,
              exposure_limit: float | None) -> Decision:
    if data_ready is not True or paused is not False:
        return Decision(False, "system_not_ready")
    values = (projected_exposure, exposure_limit)
    if any(v is None or not isfinite(v) for v in values):
        return Decision(False, "invalid_risk_inputs")
    if exposure_limit <= 0 or projected_exposure < 0:
        return Decision(False, "invalid_risk_inputs")
    if projected_exposure > exposure_limit:
        return Decision(False, "exposure_limit")
    return Decision(True, "within_example_limit")


if __name__ == "__main__":
    base = dict(data_ready=True, paused=False, exposure_limit=10.0)
    assert risk_gate(**base, projected_exposure=5.0).allowed
    assert not risk_gate(**base, projected_exposure=None).allowed
    assert not risk_gate(**base, projected_exposure=float("nan")).allowed
    assert not risk_gate(**base, projected_exposure=11.0).allowed
    print("Synthetic gate checks passed.")
