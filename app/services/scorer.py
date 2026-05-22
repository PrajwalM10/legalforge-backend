from .retriever import retrieve_similar_clauses

def risk_score_clause(clause: str, use_rag: bool = True) -> dict:
    # Keyword-based risk scoring (baseline)
    keywords = {
        "high": ["indemnify", "unlimited liability", "non-compete", "exclusive", "irrevocable", "liquidated damages"],
        "medium": ["confidential", "termination", "warranty", "governing law", "intellectual property"],
        "low": ["notices", "force majeure", "assignment", "severability"]
    }
    lower = clause.lower()
    if any(k in lower for k in keywords["high"]):
        level = "High"
        risk_type = "Financial"
        reason = "Contains high-risk terms like non-compete or unlimited liability"
    elif any(k in lower for k in keywords["medium"]):
        level = "Medium"
        risk_type = "Operational"
        reason = "Moderate risk clause – review carefully"
    else:
        level = "Low"
        risk_type = "Operational"
        reason = "Standard clause with low risk"
    
    # RAG enhancement: adjust risk based on similar clauses from Indian corpus
    if use_rag:
        similar = retrieve_similar_clauses(clause, top_k=2)
        if similar:
            # Example logic: if similar clauses exist and contain risk indicators, increase risk
            similar_text = " ".join([s["text"] for s in similar]).lower()
            if any(k in similar_text for k in keywords["high"]):
                if level == "Medium":
                    level = "High"
                    reason += " | Similar high-risk clause found in Indian contracts"
                elif level == "Low":
                    level = "Medium"
                    reason += " | Similar moderate-risk clause found in corpus"
    
    return {"level": level, "type": risk_type, "reason": reason}