from sentence_transformers import SentenceTransformer
from typing import List
import time

class EmbeddingService:
    """Service for generating embeddings using Sentence Transformers (local)"""
    
    def __init__(self):
        """Initialize the embedding service"""
        print("Loading embedding model (all-mpnet-base-v2)...")
        self.model = SentenceTransformer('all-mpnet-base-v2')
        print("Embedding model loaded.")
    
    def generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for a single text
        
        Args:
            text: Text to embed
        
        Returns:
            Embedding vector
        """
        try:
            embedding = self.model.encode(text)
            return embedding.tolist()
        except Exception as e:
            print(f"Error generating embedding: {e}")
            # Fallback (should shouldn't happen with local model unless OOM)
            return [0.0] * 768
    
    def generate_embeddings_batch(self, texts: List[str], delay: float = 0.0) -> List[List[float]]:
        """
        Generate embeddings for multiple texts
        
        Args:
            texts: List of texts to embed
            delay: Not used for local model
        
        Returns:
            List of embedding vectors
        """
        try:
            # sentence-transformers handles batching efficiently
            embeddings = self.model.encode(texts)
            return embeddings.tolist()
        except Exception as e:
            print(f"Error generating embeddings batch: {e}")
            raise
    
    def generate_query_embedding(self, query: str) -> List[float]:
        """
        Generate embedding for a query
        
        Args:
            query: Query text
        
        Returns:
            Query embedding vector
        """
        return self.generate_embedding(query)
