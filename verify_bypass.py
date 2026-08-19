import requests
import json

BASE_URL = "http://localhost:8000/api"

def test_health():
    print("Testing /health...")
    try:
        response = requests.get("http://localhost:8000/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")

def test_list_documents():
    print("\nTesting GET /documents...")
    try:
        response = requests.get(f"{BASE_URL}/documents")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print(f"Documents count: {len(response.json())}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

def test_chat_query():
    print("\nTesting POST /chat/query...")
    try:
        response = requests.post(f"{BASE_URL}/chat/query", json={"query": "hello"})
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print(f"Answer: {response.json()['answer']}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_health()
    test_list_documents()
    test_chat_query()
