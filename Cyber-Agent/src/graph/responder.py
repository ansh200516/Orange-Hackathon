# src/graph/responder.py
from typing import Any, Dict
from src.graph.state import InvestigationState
from src.schemas.report import Report

def responder_node(state: InvestigationState) -> Dict[str, Any]:
    # choose placeholders; Analyzer will replace later
    severity = state.severity or "low"
    confidence = state.confidence or 0.3
    actions = state.actions or ["monitor", "log"]

    # short summary you can improve later
    summary = (
        f"Alert {state.alert.id}: source={state.alert.source}, "
        f"indicator={state.alert.indicator} ({state.alert.indicator_type}). "
        f"Plan executed: {', '.join(state.plan) if state.plan else 'respond'}."
    )

    report = Report(
        summary=summary,
        severity=severity,
        confidence=confidence,
        iocs=[state.alert.indicator],   # TODO: later include from evidence
        actions=actions,
    )

    return {
        "report": report.model_dump(),
        "severity": severity,
        "confidence": confidence,
        "actions": actions,
        "completed": True,
    }
