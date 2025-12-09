#!/usr/bin/env python3
"""
Simple test script for bill OCR functionality
"""
import requests
import json

def test_server_connection():
    """Test if server is running"""
    try:
        response = requests.get("http://127.0.0.1:8000/api/bill-ocr/test", timeout=5)
        print(f"✅ Server connection: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   EasyOCR: {data.get('easyocr_available', 'Unknown')}")
            print(f"   Nanonets: {data.get('nanonets_available', 'Unknown')}")
        return True
    except Exception as e:
        print(f"❌ Server connection failed: {e}")
        return False

def test_debug_upload():
    """Test image upload without OCR"""
    try:
        # Create a simple test file
        files = {'file': ('test.txt', b'test content', 'image/jpeg')}
        data = {'user_id': 'test_user'}
        
        response = requests.post(
            "http://127.0.0.1:8000/api/bill-ocr/debug-upload", 
            files=files, 
            data=data,
            timeout=10
        )
        
        print(f"✅ Debug upload: {response.status_code}")
        print(f"   Response: {response.text}")
        return True
    except Exception as e:
        print(f"❌ Debug upload failed: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Bill OCR API")
    print("-" * 30)
    
    # Test server connection
    if test_server_connection():
        # Test debug upload
        test_debug_upload()
    else:
        print("❌ Cannot test further - server not accessible")