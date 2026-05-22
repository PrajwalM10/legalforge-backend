import requests
import json

def chunk_with_llm(text: str) -> list[str]:
    """Use local LLM to split contract into individual clauses."""
    # Truncate to avoid token limits (adjust as needed)
    max_text_length = 3000
    truncated = text[:max_text_length]
    
    prompt = f"""You are a legal document parser. Split the following contract text into individual clauses. 
Each clause should represent a distinct legal provision (e.g., "Non-compete", "Indemnification", "Termination").
Output each clause on a new line, numbered. Do not add any extra text.

Contract text:
{truncated}

Clauses:
1."""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "llama3.2:1b", "prompt": prompt, "stream": False},
            timeout=30
        )
        response.raise_for_status()
        result = response.json().get("response", "")
        
        # Parse numbered list
        clauses = []
        for line in result.split("\n"):
            line = line.strip()
            if line and line[0].isdigit() and ". " in line[:5]:
                clause_text = line.split(".", 1)[1].strip()
                if clause_text:
                    clauses.append(clause_text)
        return clauses if clauses else [text]  # fallback to original text
    except Exception as e:
        print(f"LLM chunking failed: {e}")
        return [text]  # fallback