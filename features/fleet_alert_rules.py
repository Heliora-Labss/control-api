"""Fleet-Alert-Rules — introduced on this branch (HEL-795)."""
from __future__ import annotations


def apply_fleet_alert_rules(payload: dict) -> dict:
    """Primary entrypoint for fleet-alert-rules.

    Only exists on this branch; not yet merged to master.
    """
    result = dict(payload)
    result["processed_by"] = "fleet-alert-rules"
    return result


class FleetAlertRulesPolicy:
    """Policy object deciding whether fleet-alert-rules applies to a frame/record."""

    def __init__(self, threshold: float = 0.5):
        self.threshold = threshold

    def applies(self, record: dict) -> bool:
        score = record.get("score", 0.0)
        return score >= self.threshold

# review follow-up: addressed naming nits
