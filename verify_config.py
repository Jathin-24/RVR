import sys
import os

# Add parent directory (project root) to sys.path
sys.path.append(os.path.abspath(os.path.join(os.getcwd(), '..')))

from backend.config import settings

def verify_config():
    print(f"Current Working Directory: {os.getcwd()}")
    print(f"Loading settings from: {settings.model_config.get('env_file')}")
    
    api_key = settings.GEMINI_API_KEY
    if api_key:
        masked_key = f"{api_key[:4]}...{api_key[-4:]}" if len(api_key) > 8 else "***"
        print(f"GEMINI_API_KEY is SET: {masked_key}")
    else:
        print("GEMINI_API_KEY is NOT SET (empty string)")

if __name__ == "__main__":
    verify_config()
