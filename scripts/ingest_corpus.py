import os
import chromadb
from sentence_transformers import SentenceTransformer
from chromadb.utils import embedding_functions

# Initialize embedding function
embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")

# Connect to ChromaDB (persistent storage)
client = chromadb.PersistentClient(path="./data/chroma_db")

# Create or get collection
collection = client.get_or_create_collection(
    name="indian_contract_clauses",
    embedding_function=embedding_fn
)

# Read corpus files
corpus_dir = "./data/corpus"
documents = []
ids = []
metadata_list = []

for idx, filename in enumerate(os.listdir(corpus_dir)):
    if filename.endswith(".txt"):
        with open(os.path.join(corpus_dir, filename), "r", encoding="utf-8") as f:
            text = f.read()
            # Split into clauses (by blank lines or "Clause X:")
            clauses = text.split("\n\n")
            for clause_idx, clause in enumerate(clauses):
                if clause.strip():
                    documents.append(clause.strip())
                    ids.append(f"{filename}_{clause_idx}")
                    metadata_list.append({"source": filename})

# Add to ChromaDB
if documents:
    collection.add(
        documents=documents,
        ids=ids,
        metadatas=metadata_list
    )
    print(f"✅ Ingested {len(documents)} clauses into ChromaDB")
else:
    print("⚠️ No .txt files found in data/corpus/")

print("Collection count:", collection.count()) 
