from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..services.review import log_review_request

router = APIRouter()

class ReviewRequest(BaseModel):
    contract_id: str
    clause_text: str
    risk_level: str
    reason: str

@router.post("/request-review")
async def request_review(review: ReviewRequest):
    """Request a human lawyer review for a high-risk clause"""
    
    if review.risk_level not in ["High", "Medium"]:
        raise HTTPException(status_code=400, detail="Review only available for Medium or High risk clauses")
    
    success = log_review_request(
        contract_id=review.contract_id,
        clause_text=review.clause_text,
        risk_level=review.risk_level,
        reason=review.reason
    )
    
    return {
        "status": "success",
        "message": "Review request logged. A lawyer will review within 24 hours.",
        "disclaimer": "This is an AI-generated risk assessment. Legal advice should be obtained from a qualified lawyer."
    }