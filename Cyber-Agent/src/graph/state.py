# src/graph/state.py

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field

from src.schemas.alert import Alert


class InvestigationState(BaseModel):
    # required now
    alert: Alert
    plan: List[str] = Field(default_factory=list)          # e.g., ["respond"] or ["check_intel","respond"]

    # near-term (keeps you from refactoring later)
    evidence: List[Dict[str, Any]] = Field(default_factory=list)  # TODO: replace dict with your Evidence model later
    report: Optional[Dict[str, Any]] = None                        # TODO: replace with Report model later

    # analyzer/responder fields (defaults let you wire nodes incrementally)
    severity: Optional[str] = None          # TODO: restrict to {"low","medium","high","critical"}
    confidence: Optional[float] = None      # 0..1
    actions: List[str] = Field(default_factory=list)

    # housekeeping (handy for checkpoints/debug)
    completed: bool = False
    meta: Dict[str, Any] = Field(default_factory=dict)     # e.g., {"run_id": "...", "schema_version": "1.0"}

    model_config = {
        "extra": "forbid",          # blocks accidental fields sneaking into state
        "validate_assignment": True # re-validate on updates
    }

    # small ergonomic helpers (LangGraph likes immutable-style updates)
    def with_update(self, **kwargs) -> "InvestigationState":
        """Return a NEW state with partial updates (avoid in-place mutations)."""
        return self.model_copy(update=kwargs)

    def add_plan_steps(self, *steps: str) -> "InvestigationState":
        """Append steps to plan and return new state."""
        new_plan = [*self.plan, *steps]
        return self.with_update(plan=new_plan)

    def add_evidence(self, ev: Dict[str, Any]) -> "InvestigationState":
        """Append one evidence item and return new state."""
        return self.with_update(evidence=[*self.evidence, ev])
