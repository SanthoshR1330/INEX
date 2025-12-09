#!/usr/bin/env python3
"""
Startup script for Bill OCR Backend Server
"""
import os
import sys
import subprocess
import time

def start_backend():
    """Start the FastAPI backend server"""
    backend_dir = r"D:\app\ai_expense_tracker\backend"
    
    try:
        # Change to backend directory
        os.chdir(backend_dir)
        print(f"📂 Changed to directory: {backend_dir}")
        
        # Start the server
        print("🚀 Starting Bill OCR Backend Server...")
        print("=" * 50)
        
        # Use subprocess to start the server
        process = subprocess.Popen([
            sys.executable, "main.py"
        ], cwd=backend_dir)
        
        print(f"🔥 Server started with PID: {process.pid}")
        print("✅ Server should be running on http://127.0.0.1:8000")
        print("🧪 Test endpoints:")
        print("   - http://127.0.0.1:8000/api/bill-ocr/test")
        print("   - http://127.0.0.1:8000/docs (API documentation)")
        print("\n💡 Press Ctrl+C to stop the server")
        
        # Wait for the process
        try:
            process.wait()
        except KeyboardInterrupt:
            print("\n🛑 Stopping server...")
            process.terminate()
            
    except Exception as e:
        print(f"❌ Failed to start server: {e}")

if __name__ == "__main__":
    start_backend()