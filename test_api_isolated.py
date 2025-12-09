import subprocess
import sys
import time

def test_api():
    script_content = '''
import requests
import json

url = "http://127.0.0.1:8000/api/auth/register"
data = {
    "name": "Test User",
    "email": "test123@example.com", 
    "password": "test123",
    "phone": "+1234567890"
}

try:
    response = requests.post(url, json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
'''
    
    with open("temp_test.py", "w") as f:
        f.write(script_content)
    
    # Give server time to start
    time.sleep(2)
    
    # Run the test
    result = subprocess.run([sys.executable, "temp_test.py"], 
                          capture_output=True, text=True)
    
    print("STDOUT:")
    print(result.stdout)
    
    if result.stderr:
        print("STDERR:")
        print(result.stderr)
    
    # Cleanup
    import os
    try:
        os.remove("temp_test.py")
    except:
        pass

if __name__ == "__main__":
    test_api()