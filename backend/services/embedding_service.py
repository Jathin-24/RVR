import google.generativeai as genai
from typing import List
from config import settings
import time


class EmbeddingService:
    """Service for generating embeddings using Google Gemini API"""
    
    def __init__(self):
        """Initialize the embedding service"""
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model_name = "models/embedding-001"
    
    def generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for a single text
        
        Args:
            text: Text to embed
        
        Returns:
            Embedding vector
        """
        try:
            if not settings.GEMINI_API_KEY:
                print("Warning: GEMINI_API_KEY not set. Using dummy embedding.")
                return [0.0] * 768

            result = genai.embed_content(
                model=self.model_name,
                content=text,
                task_type="retrieval_document"
            )
            return result['embedding']
        except Exception as e:
            print(f"Error generating embedding: {e}")
            print("Falling back to dummy embedding due to error.")
            return [0.0] * 768
    
    def generate_embeddings_batch(self, texts: List[str], delay: float = 0.1) -> List[List[float]]:
        """
        Generate embeddings for multiple texts
        
        Args:
            texts: List of texts to embed
            delay: Delay between API calls to avoid rate limiting
        
        Returns:
            List of embedding vectors
        """
        embeddings = []
        for i, text in enumerate(texts):
            try:
                embedding = self.generate_embedding(text)
                embeddings.append(embedding)
                
                # Add delay to avoid rate limiting (except for last item)
                if i < len(texts) - 1:
                    time.sleep(delay)
            except Exception as e:
                print(f"Error generating embedding for chunk {i}: {e}")
                raise
        
        return embeddings
    
    def generate_query_embedding(self, query: str) -> List[float]:
        """
        Generate embedding for a query
        
        Args:
            query: Query text
        
        Returns:
            Query embedding vector
        """
        try:
            if not settings.GEMINI_API_KEY:
                return [0.0] * 768

            result = genai.embed_content(
                model=self.model_name,
                content=query,
                task_type="retrieval_query"
            )
            return result['embedding']
        except Exception as e:
            print(f"Error generating query embedding: {e}")
            print("Falling back to dummy embedding.")
            return [0.0] * 768
