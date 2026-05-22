import chromadb
from chromadb.utils import embedding_functions

# Initialize ChromaDB client (persistent)
client = chromadb.PersistentClient(path="./data/chroma_db")
embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")

# Get collection
collection = client.get_collection(
    name="indian_contract_clauses",
    embedding_function=embedding_fn
)

def retrieve_similar_clauses(query_clause: str, top_k: int = 3) -> list:
    """Retrieve top_k similar clauses from Indian legal corpus"""
    results = collection.query(query_texts=[query_clause], n_results=top_k)
    
    similar_clauses = []
    if results['documents']:
        for doc, metadata, distance in zip(results['documents'][0], results['metadatas'][0], results['distances'][0]):
            similar_clauses.append({
                "text": doc,
                "source": metadata.get("source", "unknown"),
                "similarity_score": 1 - distance  # convert distance to similarity
            })
    return similar_clauses 
