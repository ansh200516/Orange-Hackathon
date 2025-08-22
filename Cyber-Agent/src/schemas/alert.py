'''Define a Pydantic Alert with: id: str, source: Literal["network","system","external"],
 indicator: str, timestamp: str, context: dict = {}
 
 this is essentially a schema of what an alert looks like for the agent so it can correctly
 attribute it.
 '''

from __future__ import annotations
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, Any, Optional, Literal
from pydantic import BaseModel,Field,field_validator


class AlertSource(str, Enum): # the source to alert's credential i suppose...
    network = "network"
    system = "system"
    intel = "intel" # external feed


class IndicatorType(str,Enum): # attributes based on which you indiate that its a threat.
    ip = "ip"
    domain = "domain"
    user = "user"
    host = "host"
    hash = "hash"

class Alert(BaseModel):
    id: str = Field(..., description="unique id for the alert")
    source: AlertSource = Field(..., description="who raised this alert")
    indicator: str = Field(..., description="the entity we are investigating")
    indicator_type: IndicatorType = Field(..., description="what kind of entity it is")
    timestamp: datetime = Field(..., description="when it occurred")
    context: Dict[str, Any] = Field(default_factory=dict, description="extra info")

    model_config = {
        "use_enum_values": True,
        "validate_assignment": True,
        "str_strip_whitespace": True,
    }
   
    @field_validator("timestamp", mode="before")
    @classmethod
    def _coerce_timestamp(cls, v):
        # already a datetime -> force UTC
        if isinstance(v, datetime):
            return v.astimezone(timezone.utc)
        # ISO8601 string like "2024-04-20T08:00:00Z"
        if isinstance(v, str):
            dt = datetime.fromisoformat(v.replace("Z", "+00:00"))
            return dt.astimezone(timezone.utc)
        # epoch seconds (int/float)
        if isinstance(v, (int, float)):
            return datetime.fromtimestamp(v, tz=timezone.utc)
        raise ValueError("timestamp must be datetime, ISO string, or epoch seconds")

   # handy for key correlation later.
    def ioc_key(self) -> str:
        return f"{self.indicator_type}:{self.indicator}".lower()

    # 5) Tiny helper so app/CLI code stays simple
    @classmethod
    def from_input(
        cls,
        *,
        id: str,
        source: Literal["network", "system", "intel"],
        indicator: str,
        indicator_type: Literal["ip", "domain", "user", "host", "hash"],
        timestamp: str | int | float | datetime,
        **context: Any,
    ) -> "Alert":
        return cls(
            id=id,
            source=AlertSource(source),
            indicator=indicator,
            indicator_type=IndicatorType(indicator_type),
            timestamp=timestamp,
            context=context or {},
        )


