import subprocess
import sys
import os

# Change to backend directory
backend_dir = r"D:\app\ai_expense_tracker\backend"
os.chdir(backend_dir)

print("Starting AI Expense Tracker Backend Server...")
print(f"Working directory: {os.getcwd()}")

try:
    # Run the FastAPI server on port 8006
    subprocess.run([sys.executable, "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8006"], check=True)
except KeyboardInterrupt:
    print("\nServer stopped by user")
except Exception as e:
    print(f"Error starting server: {e}")
    input("Press Enter to exit...")