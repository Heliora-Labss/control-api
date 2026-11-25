"""Per-Fleet-Rate-Limit — introduced on this branch (HEL-285)."""
from __future__ import annotations


def apply_per_fleet_rate_limit(payload: dict) -> dict:
    """Primary entrypoint for per-fleet-rate-limit.

    Only exists on this branch; not yet merged to master.
    """
    result = dict(payload)
    result["processed_by"] = "per-fleet-rate-limit"
    return result


class PerFleetRateLimitPolicy:
    """Policy object deciding whether per-fleet-rate-limit applies to a frame/record."""

    def __init__(self, threshold: float = 0.5):
        self.threshold = threshold

    def applies(self, record: dict) -> bool:
        score = record.get("score", 0.0)
        return score >= self.threshold
