import requests
import json

def test_server():
    base_url = "http://127.0.0.1:8000"
    
    # Test basic server
    try:
        print("Testing server connection...")
        response = requests.get(f"{base_url}/", timeout=5)
        print(f"✓ Server responding: {response.status_code}")
    except Exception as e:
        print(f"✗ Server not responding: {e}")
        return False
    
    # Test OCR health endpoint
    try:
        print("Testing OCR health endpoint...")
        response = requests.get(f"{base_url}/api/bill-ocr/test", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"✓ OCR service status: {data}")
            return True
        else:
            print(f"✗ OCR endpoint error: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"✗ OCR endpoint failed: {e}")
        return False

if __name__ == "__main__":
    test_server()