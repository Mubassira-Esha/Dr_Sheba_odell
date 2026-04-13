#!/usr/bin/env python3
"""
DrSeba Healthcare Project Setup Orchestrator
Runs all setup steps sequentially: MySQL setup, migrations, demo data, server start
"""

import os
import sys
import subprocess
import time

# Change to project directory
os.chdir("d:\\Drseba main")
project_root = os.getcwd()

print("=" * 60)
print("DrSeba Healthcare Project Setup")
print("=" * 60)
print(f"Project directory: {project_root}\n")

# Step 1: Check MySQL service
print("\n[STEP 1] Checking MySQL Service...")
print("-" * 60)
try:
    result = subprocess.run(
        ['powershell.exe', '-Command', 'Get-Service | Where-Object {$_.Name -like "*MySQL*"}'],
        capture_output=True,
        text=True,
        timeout=10
    )
    if result.stdout:
        print("[OK] MySQL service information:")
        print(result.stdout)
    else:
        print("[!] MySQL service status: Not found or not running")
        print("Note: If MySQL is not running, please start it manually")
except Exception as e:
    print(f"[!] Could not check MySQL service: {e}")
    print("Note: Continuing with setup anyway...")

# Step 2: Check/Create virtual environment
print("\n[STEP 2] Checking Python Virtual Environment...")
print("-" * 60)
venv_path = os.path.join(project_root, "venv")
if not os.path.exists(venv_path):
    print(f"[!] Virtual environment not found at {venv_path}")
    print("[OK] Creating virtual environment...")
    try:
        subprocess.run(
            [sys.executable, "-m", "venv", "venv"],
            check=True,
            capture_output=True,
            timeout=60
        )
        print("[OK] Virtual environment created successfully")
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Failed to create virtual environment: {e}")
        sys.exit(1)
else:
    print("[OK] Virtual environment already exists")

# Step 3: Install requirements
print("\n[STEP 3] Installing Requirements...")
print("-" * 60)
try:
    # Get the pip executable from venv
    if sys.platform == "win32":
        pip_exe = os.path.join(venv_path, "Scripts", "pip.exe")
    else:
        pip_exe = os.path.join(venv_path, "bin", "pip")
    
    print("Installing packages from requirements.txt...")
    result = subprocess.run(
        [pip_exe, "install", "-r", "requirements.txt"],
        capture_output=True,
        text=True,
        timeout=300
    )
    if result.returncode == 0:
        print("[OK] Requirements installed successfully")
    else:
        print(f"[!] Some requirements installation warnings:")
        print(result.stderr)
except Exception as e:
    print(f"[WARNING] Could not install requirements: {e}")
    print("Continuing anyway...\n")

# Step 4: Run MySQL setup script
print("\n[STEP 4] Setting Up MySQL Database...")
print("-" * 60)
try:
    # Get Python from venv
    if sys.platform == "win32":
        python_exe = os.path.join(venv_path, "Scripts", "python.exe")
    else:
        python_exe = os.path.join(venv_path, "bin", "python")
    
    # Fallback to system python if venv python not found
    if not os.path.exists(python_exe):
        python_exe = sys.executable
        print(f"Using system Python: {python_exe}")
    
    print("Running setup_mysql.py...")
    result = subprocess.run(
        [python_exe, "setup_mysql.py"],
        capture_output=True,
        text=True,
        timeout=30
    )
    print(result.stdout)
    if result.stderr:
        print("Warnings/Errors:")
        print(result.stderr)
    if result.returncode != 0:
        print(f"[WARNING] MySQL setup completed with exit code: {result.returncode}")
        print("Continuing with migrations...\n")
except Exception as e:
    print(f"[WARNING] MySQL setup error: {e}")
    print("Continuing with migrations...\n")

# Step 5: Run migrations
print("\n[STEP 5] Running Django Migrations...")
print("-" * 60)
try:
    print("Running migrations...")
    result = subprocess.run(
        [python_exe, "manage.py", "migrate"],
        capture_output=True,
        text=True,
        timeout=60
    )
    print(result.stdout)
    if result.stderr and "warning" not in result.stderr.lower():
        print("Errors:")
        print(result.stderr)
    if result.returncode == 0:
        print("[OK] Migrations completed successfully")
    else:
        print(f"[WARNING] Migrations completed with exit code: {result.returncode}")
except Exception as e:
    print(f"[ERROR] Migrations failed: {e}")
    sys.exit(1)

# Step 6: Load demo data
print("\n[STEP 6] Loading Demo Data...")
print("-" * 60)
try:
    print("Running setup_demo_data.py...")
    result = subprocess.run(
        [python_exe, "setup_demo_data.py"],
        capture_output=True,
        text=True,
        timeout=60
    )
    print(result.stdout)
    if result.stderr:
        print("Warnings/Messages:")
        print(result.stderr)
    if result.returncode == 0:
        print("[OK] Demo data loaded successfully")
    else:
        print(f"[WARNING] Demo data setup completed with exit code: {result.returncode}")
except Exception as e:
    print(f"[WARNING] Demo data setup error: {e}")
    print("Continuing anyway...\n")

# Final Summary
print("\n" + "=" * 60)
print("SETUP COMPLETE!")
print("=" * 60)
print("\nNext steps to start the server:")
print("  1. Activate virtual environment (if not already active)")
print("     Windows: venv\\Scripts\\activate.bat")
print("     Unix/Mac: source venv/bin/activate")
print("\n  2. Start the development server:")
print("     python manage.py runserver")
print("\n  3. Access the application:")
print("     Main App: http://127.0.0.1:8000/")
print("     Admin: http://127.0.0.1:8000/admin/")
print("=" * 60)

# Ask if user wants to start server
print("\nWould you like to start the development server now?")
print("NOTE: You can always start it later manually with: python manage.py runserver")
response = input("Start server? (y/n): ").strip().lower()

if response == 'y':
    print("\n" + "=" * 60)
    print("Starting Django Development Server...")
    print("=" * 60)
    print("Server running on http://127.0.0.1:8000/")
    print("Press Ctrl+C to stop\n")
    try:
        subprocess.run([python_exe, "manage.py", "runserver"])
    except KeyboardInterrupt:
        print("\n\nServer stopped by user")
else:
    print("\nSetup complete! You can start the server anytime with:")
    print("  python manage.py runserver")
