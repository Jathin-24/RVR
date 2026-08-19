import sys
import os
import json

# Add backend to path
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from backend.services.document_processor import DocumentProcessor
from backend.services.embedding_service import EmbeddingService
from backend.services.vector_store import VectorStore

def verify_flow():
    print("🚀 Starting Vector Flow Verification...")
    
    # 1. Initialize services
    proc = DocumentProcessor()
    embedder = EmbeddingService()
    store = VectorStore()
    
    # 2. Sample data
    text = "The RVR & JC College of Engineering was established in 1985. It is located in Guntur, Andhra Pradesh."
    print(f"📝 Sample Text: {text[:50]}...")
    
    # 3. Process (Chunk)
    chunks = proc.chunk_text(text, chunk_size=100, overlap=20)
    print(f"✂️ Created {len(chunks)} chunks.")
    
    # 4. Embed
    print("🧠 Generating embeddings...")
    embeddings = embedder.generate_embeddings_batch(chunks)
    print(f"✅ Generated {len(embeddings)} vectors of dimension {len(embeddings[0])}")
    
    # 5. Store
    ids = [f"test_chunk_{i}" for i in range(len(chunks))]
    metadatas = [{"source": "test", "text": c} for c in chunks]
    
    print("💾 Storing in ChromaDB...")
    store.add_documents(embeddings, chunks, metadatas, ids)
    print("✅ Successfully stored.")
    
    # 6. Search
    query = "When was RVR & JC College established?"
    print(f"🔍 Searching for: '{query}'")
    query_vector = embedder.generate_query_embedding(query)
    results = store.search(query_vector, n_results=1)
    
    if results['documents'] and results['documents'][0]:
        print(f"🎯 Result found: {results['documents'][0][0]}")
    else:
        print("❌ No results found!")
    
    # Clean up test data
    store.delete_by_ids(ids)
    print("🧹 Cleaned up test IDs.")

if __name__ == "__main__":
    verify_flow()
