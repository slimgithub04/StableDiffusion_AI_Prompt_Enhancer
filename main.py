import os
import sys
import subprocess
import time
from pathlib import Path

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.absolute()
BACKEND_DIR = PROJECT_ROOT / "backend"
FRONTEND_DIR = PROJECT_ROOT / "frontend"
STATIC_DIR = PROJECT_ROOT / "static"

# Ensure the static directory exists
os.makedirs(str(STATIC_DIR), exist_ok=True)

def build_frontend():
    """Build the frontend if the static directory is empty"""
    # Check if static directory is empty
    if not any(STATIC_DIR.iterdir()):
        print("\n📦 Static directory is empty. Building frontend...")
        os.chdir(str(FRONTEND_DIR))
        
        # Install npm dependencies
        print("\n📥 Installing npm dependencies...")
        subprocess.run(["npm", "install"], check=True)
        
        # Build the frontend
        print("\n🔨 Building frontend...")
        subprocess.run(["npm", "run", "build"], check=True)
        
        print("\n✅ Frontend built successfully!")
    else:
        print("\n✅ Static directory already contains frontend files.")

def run_backend():
    """Run the backend server"""
    print("\n🚀 Starting backend server...")
    os.chdir(str(BACKEND_DIR))
    
    # Check if requirements are installed
    try:
        # Try to import FastAPI to check if dependencies are installed
        import fastapi
        print("\n✅ Dependencies already installed.")
    except ImportError:
        # Install dependencies if not already installed
        print("\n📥 Installing backend dependencies...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
    
    # Run the backend
    print("\n🌐 Starting Decor AI Studio server...")
    print("\n🔗 The application will be available at http://localhost:8000")
    subprocess.run([sys.executable, "main.py"])

def main():
    """Main function to run the application"""
    print("\n🎨 Welcome to Decor AI Studio! 🎨")
    
    try:
        # Build the frontend
        build_frontend()
        
        # Run the backend
        run_backend()
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())