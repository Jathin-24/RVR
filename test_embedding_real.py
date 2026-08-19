
import sys
import os

# Add the backend directory to sys.path
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from backend.config import settings
from backend.services.embedding_service import EmbeddingService

def test_embedding():
    print(f"API Key present: {bool(settings.GEMINI_API_KEY)}")
    # limit printing key to first few chars
    if settings.GEMINI_API_KEY:
        print(f"API Key starts with: {settings.GEMINI_API_KEY[:5]}...")
    
    service = EmbeddingService()
    try:
        embedding = service.generate_embedding("This is a test sentence.")
        
        if all(x == 0.0 for x in embedding):
            print("Received DUMMY embedding (all zeros).")
        else:
            print(f"Received REAL embedding. Length: {len(embedding)}")
            print(f"First 5 values: {embedding[:5]}")
            
    except Exception as e:
        print(f"Exception during embedding generation: {e}")

if __name__ == "__main__":
    test_embedding()
