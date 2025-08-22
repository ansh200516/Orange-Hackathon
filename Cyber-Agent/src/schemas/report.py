'''
Define a Pydantic Report with: summary: str, severity: Literal["low","medium","high","critical"],.
 confidence: float, iocs: list[str], actions: list[str]
'''
# src/schemas/report.py
from pydantic import BaseModel, Field
from typing import List

class Report(BaseModel):
    # TODO: tighten types/text as you like
    summary: str = Field(..., description="human-readable 3–5 lines")
    severity: str = Field(..., description='one of: low|medium|high|critical')
    confidence: float = Field(..., ge=0.0, le=1.0)
    iocs: List[str] = Field(default_factory=list)
    actions: List[str] = Field(default_factory=list)
