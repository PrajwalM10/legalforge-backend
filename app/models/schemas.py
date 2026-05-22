from pydantic import BaseModel
from typing import List, Optional

class ClauseRisk(BaseModel):
    clause_text: str
    risk_level: str
    risk_type: str
    reason: str
    suggested_edit: Optional[str] = None
    reason_hindi: Optional[str] = None  # new field

class ContractAnalysis(BaseModel):
    filename: str
    clauses: List[ClauseRisk]
    overall_risk_score: float