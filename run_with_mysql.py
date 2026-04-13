#!/usr/bin/env python
"""
Complete MySQL Setup and Run Script for DrSeba Healthcare Platform
This script handles everything needed to run the project with MySQL
"""

import os
import sys
import subprocess
import time
from pathlib import Path

def run_command(cmd, description=""):
    """Run a command and return success status"""
    print(f"\n{'='*60}")
    if description:
        print(f"📋 {description}")
    print(f"{'='*60}")
    print(f"▶ Command: {cmd}")
    print()
    
    try:
        result = subprocess.run(cmd, shell=True, cwd=r"d:\Drseba main")
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("🏥 DrSeba Healthcare Platform - MySQL Setup & Run")
    print("="*60)
    
    os.chdir(r"d:\Drseba main")
    
    # Step 1: Activate virtual environment and install dependencies
    print("\n" + "="*60)
    print("Step 1️⃣ : Checking virtual environment...")
    print("="*60)
    
    venv_python = r"venv\Scripts\python.exe"
    venv_pip = r"venv\Scripts\pip.exe"
    
    if not os.path.exists(venv_python):
        print("⚠️  Virtual environment not found. Creating...")
        if not run_command("python -m venv venv", "Creating virtual environment"):
            print("❌ Failed to create virtual environment")
            sys.exit(1)
    
    print("✓ Virtual environment found")
    
    # Step 2: Install dependencies
    print("\n" + "="*60)
    print("Step 2️⃣ : Installing dependencies...")
    print("="*60)
    
    if not run_command(f"{venv_pip} install -q -r requirements.txt", "Installing Python packages"):
        print("⚠️  Some packages may not have installed correctly")
    
    # Step 3: Set up MySQL database
    print("\n" + "="*60)
    print("Step 3️⃣ : Setting up MySQL database...")
    print("="*60)
    
    # Try to set up MySQL
    mysql_setup_cmd = f"{venv_python} setup_mysql.py"
    print(f"Running: {mysql_setup_cmd}\n")
    
    try:
        result = subprocess.run(
            mysql_setup_cmd, 
            shell=True, 
            cwd=r"d:\Drseba main",
            capture_output=False
        )
        
        if result.returncode != 0:
            print("\n⚠️  MySQL setup encountered issues")
            print("This may be due to:")
            print("  - MySQL not running")
            print("  - Incorrect root password")
            print("  - MySQL not installed")
            print("\nWill attempt to continue with SQLite as fallback...")
    except Exception as e:
        print(f"⚠️  Could not run MySQL setup: {e}")
    
    # Step 4: Run migrations
    print("\n" + "="*60)
    print("Step 4️⃣ : Running database migrations...")
    print("="*60)
    
    if not run_command(f"{venv_python} manage.py migrate", "Applying database migrations"):
        print("❌ Migrations failed")
        print("Attempting SQLite fallback...")
        os.environ['DB_ENGINE'] = 'django.db.backends.sqlite3'
        if not run_command(f"{venv_python} manage.py migrate", "Applying SQLite migrations"):
            print("❌ Failed to apply migrations")
            sys.exit(1)
    
    print("✓ Migrations completed successfully")
    
    # Step 5: Load demo data
    print("\n" + "="*60)
    print("Step 5️⃣ : Loading demo data...")
    print("="*60)
    
    if os.path.exists("setup_demo_data.py"):
        if not run_command(f"{venv_python} setup_demo_data.py", "Loading demo appointments and data"):
            print("⚠️  Demo data loading failed, but application is still functional")
    else:
        print("⚠️  Demo data script not found")
    
    # Step 6: Collect static files
    print("\n" + "="*60)
    print("Step 6️⃣ : Preparing static files...")
    print("="*60)
    
    run_command(f"{venv_python} manage.py collectstatic --noinput", "Collecting static files")
    
    # Step 7: Run the development server
    print("\n" + "="*60)
    print("Step 7️⃣ : Starting Development Server...")
    print("="*60)
    print("""
✅ Setup Complete! Starting the development server...

🌐 Server will be available at:
   - Main: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

To stop the server: Press Ctrl+C

""")
    
    print("="*60)
    time.sleep(2)
    
    # Start the server
    subprocess.run(f"{venv_python} manage.py runserver", shell=True, cwd=r"d:\Drseba main")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✓ Server stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
