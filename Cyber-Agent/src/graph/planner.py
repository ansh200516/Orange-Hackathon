# src/graph/planner.py

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any, Dict, Iterable, List

from src.graph.state import InvestigationState
from src.config import settings  # expect: PLAN_VERSION, PLAN_WINDOW_MINUTES, ENABLE_* flags

# 1) Canonical step set (prevents typos downstream)
ALLOWED_STEPS: tuple[str, ...] = (
    "check_intel",
    "check_system",
    "check_network",
    "correlate",
    "analyze",
    "respond",
)

# 2) Helpers you shouldn't have to re-invent
def _dedupe_preserve_order(steps: Iterable[str]) -> List[str]:
    seen = set()
    out: List[str] = []
    for s in steps:
        if s in ALLOWED_STEPS and s not in seen:
            out.append(s)
            seen.add(s)
    return out

def _append_respond(plan: List[str]) -> List[str]:
    return plan if (plan and plan[-1] == "respond") else [*plan, "respond"]

def _compute_window(ts: datetime, minutes: int) -> Dict[str, str]:
    """ISO8601 UTC window that tools can read, e.g., for flow queries."""
    ts = ts.astimezone(timezone.utc)
    delta = timedelta(minutes=int(minutes))
    start = (ts - delta).isoformat().replace("+00:00", "Z")
    end = (ts + delta).isoformat().replace("+00:00", "Z")
    return {"start": start, "end": end}

def _gate_by_availability(steps: List[str]) -> List[str]:
    gated = []
    for s in steps:
        if s == "check_intel" and not getattr(settings, "ENABLE_INTEL", True):
            continue
        if s == "check_system" and not getattr(settings, "ENABLE_SYSTEM", True):
            continue
        if s == "check_network" and not getattr(settings, "ENABLE_NETWORK", True):
            continue
        gated.append(s)
    return gated


# 3) Main node: pure, deterministic, returns partial state update
def planner_node(state: InvestigationState) -> Dict[str, Any]:
    alert = state.alert

    # ---- short-circuit examples (fill in your domain logic) ----
    # e.g., trivial-benign hints from context
    ctx = alert.context or {}
    if str(ctx.get("threat", "")).lower() == "no":
        plan = ["respond"]
        reason = "short-circuit: context indicates no threat"
    else:
        # ---- base plan selection (YOU tune this mapping) ----
        base: List[str] = []
        if alert.source == "intel":
            base = ["check_intel", "check_network", "check_system"]
            reason = "intel-first: external IOC, corroborate with network/system"
        elif alert.source == "network":
            # TIP: branch by indicator_type if you like (ip vs ip_pair, etc.)
            base = ["check_network", "check_intel", "check_system"]
            reason = "network-first: flows originated the alert"
        elif alert.source == "system":
            base = ["check_system", "check_intel", "check_network"]
            reason = "system-first: host telemetry originated the alert"
        else:
            base = []
            reason = f"default: unknown source={alert.source}, minimal plan"

        # Always end with correlation → analyze → respond
        base += ["correlate", "analyze", "respond"]

        # Gate by availability flags (skip steps you haven't wired yet)
        plan = _gate_by_availability(base)

        # Remove duplicates, enforce canonical order
        plan = _dedupe_preserve_order(plan)

        # Ensure we end with respond (safety)
        plan = _append_respond(plan)

    # ---- merge with any existing steps (idempotent) ----
    if state.plan:
        plan = _dedupe_preserve_order([*state.plan, *plan])
        plan = _append_respond(plan)

    # ---- set window + meta (tools will just consume these) ----
    window = _compute_window(
        ts=alert.timestamp,
        minutes=getattr(settings, "PLAN_WINDOW_MINUTES", 120),
    )

    meta = dict(state.meta)  # shallow copy
    meta.update({
        "plan_reason": reason,
        "plan_version": getattr(settings, "PLAN_VERSION", "v1"),
        "window": window,
    })

    # Return a PARTIAL update only (LangGraph merges it into state)
    return {"plan": plan, "meta": meta}
