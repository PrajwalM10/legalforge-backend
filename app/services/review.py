import json
import datetime
import os

REVIEW_LOG_FILE = "data/review_requests.json"

def log_review_request(contract_id: str, clause_text: str, risk_level: str, reason: str):
    """Log review request to a JSON file (simulates sending to a lawyer)"""
    
    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)
    
    # Load existing requests
    if os.path.exists(REVIEW_LOG_FILE):
        with open(REVIEW_LOG_FILE, "r") as f:
            try:
                requests = json.load(f)
            except:
                requests = []
    else:
        requests = []
    
    # Add new request
    new_request = {
        "contract_id": contract_id,
        "clause_text": clause_text,
        "risk_level": risk_level,
        "reason": reason,
        "timestamp": datetime.datetime.now().isoformat(),
        "status": "pending"
    }
    requests.append(new_request)
    
    # Save back
    with open(REVIEW_LOG_FILE, "w") as f:
        json.dump(requests, f, indent=2)
    
    # Simulate email (print to terminal)
    print("\n" + "="*50)
    print(f"📧 LAWYER REVIEW REQUESTED")
    print(f"Contract: {contract_id}")
    print(f"Risk Level: {risk_level}")
    print(f"Reason: {reason}")
    print(f"Clause: {clause_text[:200]}...")
    print("="*50 + "\n")
    
    return True