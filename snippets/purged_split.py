"""Illustrative forward split. Integer timestamps; half-open label intervals.
Not the production RIDGE splitter or a complete cross-validation framework.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Sample:
    decision: int
    label_end: int


def forward_split(samples: list[Sample], test_start: int, test_end: int,
                  gap: int = 0) -> tuple[list[int], list[int]]:
    if gap < 0 or test_start >= test_end:
        raise ValueError("invalid split boundary")
    if any(s.label_end <= s.decision for s in samples):
        raise ValueError("invalid label interval")
    # Earlier observations only; purge labels crossing the cutoff.
    # The gap is a pre-test separation, not a post-test embargo.
    cutoff = test_start - gap
    train = [i for i, s in enumerate(samples)
             if s.decision < cutoff and s.label_end <= cutoff]
    test = [i for i, s in enumerate(samples)
            if test_start <= s.decision < test_end]
    return train, test


if __name__ == "__main__":
    rows = [Sample(0, 2), Sample(2, 5), Sample(4, 7), Sample(6, 8)]
    train, test = forward_split(rows, test_start=6, test_end=9, gap=1)
    assert train == [0, 1] and test == [3]
    print("Synthetic split checks passed.")
