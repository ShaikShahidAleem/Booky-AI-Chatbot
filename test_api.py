"""
Quick test script to verify the API is working properly
"""
import requests
import json

API_URL = "http://localhost:8000"

def test_health():
    """Test the health endpoint"""
    print("Testing health endpoint...")
    response = requests.get(f"{API_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_chat(message):
    """Test the chat endpoint"""
    print(f"Testing chat with message: '{message}'")
    response = requests.post(
        f"{API_URL}/chat",
        json={
            "message": message,
            "session_id": "test_session",
            "source_preference": "both"
        }
    )
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Response: {data['response']}\n")
    else:
        print(f"Error: {response.text}\n")

if __name__ == "__main__":
    print("=" * 60)
    print("Book Chatbot API Test")
    print("=" * 60 + "\n")
    
    # Test health
    test_health()
    
    # Test various queries
    test_queries = [
        "Find books by Stephen King",
        "Show me science fiction books",
        "What's the rating of Harry Potter?",
        "Recommend some good books"
    ]
    
    for query in test_queries:
        test_chat(query)
        print("-" * 60 + "\n")
