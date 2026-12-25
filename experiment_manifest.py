"""Illustrative content identity for a versioned experiment manifest."""
from hashlib import sha256
import json


def experiment_id(manifest: dict) -> str:
    canonical = json.dumps(manifest, sort_keys=True,
                           separators=(",", ":"), allow_nan=False)
    return sha256(canonical.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    # Synthetic identifiers only; no strategy settings or real artifact paths.
    manifest = {
        "schema": 1,
        "dataset": "demo-data-v1",
        "features": "demo-features-v1",
        "strategy": "demo-strategy-v1",
        "model": "demo-model-v1",
        "code": "demo-code-v1",
        "evaluation": "demo-protocol-v1",
    }
    assert experiment_id(manifest) == experiment_id(dict(reversed(list(manifest.items()))))
    assert experiment_id(manifest) != experiment_id({**manifest, "model": "demo-model-v2"})
    print("Synthetic manifest checks passed.")
