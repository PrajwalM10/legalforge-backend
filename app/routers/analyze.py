from fastapi import APIRouter, UploadFile, File, HTTPException
from ..services.extractor import extract_text_from_pdf
from ..services.chunker import chunk_by_clauses
from ..services.scorer import risk_score_clause
from ..services.translator import translate_to_hindi
from ..models.schemas import ContractAnalysis, ClauseRisk

router = APIRouter()

@router.post("/analyze", response_model=ContractAnalysis)
async def analyze_contract(file: UploadFile = File(...)):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    contents = await file.read()
    text = await extract_text_from_pdf(contents)
    if not text.strip():
        raise HTTPException(status_code=400, detail="No text could be extracted from PDF")
    
    clauses = chunk_by_clauses(text)
    
    clause_risks = []
    for clause in clauses:
        score = risk_score_clause(clause)
        reason_en = score["reason"]
        reason_hi = translate_to_hindi(reason_en) if reason_en else None
        clause_risks.append(ClauseRisk(
            clause_text=clause[:300],
            risk_level=score["level"],
            risk_type=score["type"],
            reason=reason_en,
            reason_hindi=reason_hi
        ))
    
    if clause_risks:
        high_count = sum(1 for c in clause_risks if c.risk_level == "High")
        overall = (high_count / len(clause_risks)) * 100
    else:
        overall = 0
    
    return ContractAnalysis(
        filename=file.filename,
        clauses=clause_risks,
        overall_risk_score=overall
    )