import requests
import os

def test_upload():
    url = "http://localhost:8000/api/documents/upload"
    file_path = "test_doc.txt"
    log_path = "test_upload_log.txt"
    
    with open(log_path, "w") as log:
        log.write("Starting upload test...\n")
        if not os.path.exists(file_path):
            with open(file_path, "w") as f:
                f.write("This is a test document content for RAG validation.")
        
        with open(file_path, "rb") as f:
            files = {"file": (file_path, f, "text/plain")}
            try:
                response = requests.post(url, files=files)
                log.write(f"Status: {response.status_code}\n")
                log.write(f"Response: {response.text}\n")
            except Exception as e:
                log.write(f"Error: {e}\n")

if __name__ == "__main__":
    test_upload()
