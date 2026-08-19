
import google.generativeai as genai
import os

api_key = "AIzaSyApCXlR-tpiYKLphQPmuSV-Tq49ij92zL8"
genai.configure(api_key=api_key)

try:
    model = "models/embedding-001"
    result = genai.embed_content(
        model=model,
        content="Hello world",
        task_type="retrieval_document"
    )
    print("SUCCESS")
    print(f"Embedding length: {len(result['embedding'])}")
except Exception as e:
    print(f"ERROR: {e}")
