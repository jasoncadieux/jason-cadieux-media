"""Structured claim records and type-aware G1 (spec A5)."""
from dataclasses import dataclass, field
from typing import Optional, List

TYPES = {"SOURCED", "DERIVED", "HYPOTHETICAL"}


@dataclass
class Claim:
    id: str
    text: str
    type: str
    value: Optional[float] = None
    unit: str = ""
    period: str = ""
    source_id: str = ""          # registry record id (SOURCED)
    evidence: str = ""           # snippet / table cell fetched this run (SOURCED)
    fetched_at: str = ""
    status: str = ""             # preliminary / revised / final
    inputs: List[str] = field(default_factory=list)   # claim ids (DERIVED)
    formula: str = ""            # function name + version (DERIVED)
    assumptions: str = ""        # HYPOTHETICAL


def g1(claim: Claim) -> str:
    """PASS / FAIL / UNKNOWN for one claim record."""
    if claim.type not in TYPES:
        return "FAIL"
    if claim.type == "SOURCED":
        if not (claim.source_id and claim.evidence and claim.period and claim.fetched_at):
            return "UNKNOWN"
        return "PASS"
    if claim.type == "DERIVED":
        return "PASS" if (claim.inputs and claim.formula) else "UNKNOWN"
    return "PASS" if claim.assumptions else "UNKNOWN"
