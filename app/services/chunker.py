import re
from .llm_chunker import chunk_with_llm

def chunk_by_clauses(text: str, use_llm: bool = True) -> list[str]:
    """Split contract text into clauses using LLM (preferred) or regex fallback."""
    if use_llm and len(text) > 200:  # only use LLM for longer texts
        try:
            llm_chunks = chunk_with_llm(text)
            if llm_chunks and len(llm_chunks) > 1:  # accept if we got at least 2 clauses
                return llm_chunks
        except Exception as e:
            print(f"LLM chunking error, falling back to regex: {e}")
    
    # Regex fallback (original method)
    pattern = r'(?=\n\d+\.\s+|\n[A-Z][A-Z\s]+:)'
    chunks = re.split(pattern, text)
    return [chunk.strip() for chunk in chunks if chunk.strip()]