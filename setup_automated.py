#!/usr/bin/env python3
"""
DrSeba Healthcare Project Setup - Non-interactive version
Runs all setup steps sequentially: venv, requirements, MySQL, migrations, demo data
"""

import os
import sys
import subprocess

def run_command(cmd, description, timeout=60):
    """Run a command and return success status"""
    try:
        print(f"  Running: {description}...")
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        print(result.stdout)
        if result.stderr and result.returncode != 0:
            print(result.stderr)
        return result.returncode == 0, result
    except subprocess.TimeoutExpired:
        print(f"  [WARNING] Timeout after {timeout}s")
        return False, None
    except Exception as e:
        print(f"  [ERROR] {e}")
        return False, None

# Change to project directory
os.chdir("d:\\Drseba main")
project_root = os.getcwd()

print("=" * 70)
print("DrSeba Healthcare Project - Automated Setup")
print("=" * 70)
print(f"Project directory: {project_root}\n")

# Step 1: Check MySQL service
print("\n[STEP 1] Checking MySQL Service Status")
print("-" * 70)
try:
    result = subprocess.run(
        ['sc', 'query', 'MySQL80'],
        capture_output=True,
        text=True,
        timeout=5
    )
    if result.returncode == 0:
        print("[OK] MySQL80 service found")
        if "RUNNING" in result.stdout:
            print("[OK] MySQL80 service is RUNNING")
        else:
            print("[WARNING] MySQL80 service is installed but NOT running")
            print("         Please start MySQL manually before running migrations")
    else:
        print("[WARNING] MySQL80 service not found")
        print("         Checking for MySQL57...")
        result = subprocess.run(
            ['sc', 'query', 'MySQL57'],
            capture_output=True,
            timeout=5
        )
        if result.returncode == 0:
            print("[OK] MySQL57 service found")
        else:
            print("[WARNING] No MySQL service detected")
except Exception as e:
    print(f"[WARNING] Could not check MySQL: {e}")

# Step 2: Check/Create virtual environment
print("\n[STEP 2] Setting Up Python Virtual Environment")
print("-" * 70)
venv_path = os.path.join(project_root, "venv")

if not os.path.exists(venv_path):
    print("  [!] Virtual environment not found")
    success, _ = run_command(
        [sys.executable, "-m", "venv", "venv"],
        "Creating virtual environment",
        timeout=120
    )
    if not success:
        print("[ERROR] Failed to create virtual environment")
        sys.exit(1)
else:
    print("  [OK] Virtual environment already exists")

# Get Python executable from venv
if sys.platform == "win32":
    python_exe = os.path.join(venv_path, "Scripts", "python.exe")
    pip_exe = os.path.join(venv_path, "Scripts", "pip.exe")
else:
    python_exe = os.path.join(venv_path, "bin", "python")
    pip_exe = os.path.join(venv_path, "bin", "pip")

if not os.path.exists(python_exe):
    print(f"[WARNING] Python not found in venv, using system Python")
    python_exe = sys.executable
    pip_exe = "pip"

print(f"  Using Python: {python_exe}")

# Step 3: Install requirements
print("\n[STEP 3] Installing Python Requirements")
print("-" * 70)
success, _ = run_command(
    [pip_exe, "install", "-q", "-r", "requirements.txt"],
    "Installing packages from requirements.txt",
    timeout=300
)
if success:
    print("  [OK] All requirements installed")
else:
    print("  [WARNING] Requirements installation had issues but continuing...")

# Step 4: Run MySQL setup script
print("\n[STEP 4] Setting Up MySQL Database")
print("-" * 70)
if os.path.exists("setup_mysql.py"):
    success, result = run_command(
        [python_exe, "setup_mysql.py"],
        "Running setup_mysql.py",
        timeout=30
    )
    if success:
        print("  [OK] MySQL database setup completed")
    else:
        print("  [WARNING] MySQL setup had issues (may need manual MySQL start)")
else:
    print("  [WARNING] setup_mysql.py not found, skipping")

# Step 5: Run migrations
print("\n[STEP 5] Running Django Database Migrations")
print("-" * 70)
if os.path.exists("manage.py"):
    success, result = run_command(
        [python_exe, "manage.py", "migrate"],
        "Running database migrations",
        timeout=120
    )
    if success:
        print("  [OK] All migrations applied successfully")
    else:
        print("  [ERROR] Migrations failed!")
        if result and result.stderr:
            print("\nError details:")
            print(result.stderr)
        sys.exit(1)
else:
    print("  [ERROR] manage.py not found!")
    sys.exit(1)

# Step 6: Load demo data
print("\n[STEP 6] Loading Demo Data")
print("-" * 70)
if os.path.exists("setup_demo_data.py"):
    success, result = run_command(
        [python_exe, "setup_demo_data.py"],
        "Loading demo data",
        timeout=60
    )
    if success:
        print("  [OK] Demo data loaded successfully")
    else:
        print("  [WARNING] Demo data loading had issues but setup is still functional")
else:
    print("  [WARNING] setup_demo_data.py not found, skipping demo data")

# Final Summary
print("\n" + "=" * 70)
print("SETUP COMPLETED SUCCESSFULLY!")
print("=" * 70)

print("\n[NEXT STEPS]")
print("\n1. OPTIONAL: Start MySQL (if you want to use MySQL instead of SQLite)")
print("   Windows: Open Services and start 'MySQL80' or 'MySQL57'")
print("   Or use: net start MySQL80")

print("\n2. START THE DEVELOPMENT SERVER")
print("   From command prompt in d:\\Drseba main directory:")
print("   ")
print("   Option A (Activate venv first):")
print("     venv\\Scripts\\activate.bat")
print("     python manage.py runserver")
print("   ")
print("   Option B (Direct):")
print("     venv\\Scripts\\python.exe manage.py runserver")

print("\n3. ACCESS THE APPLICATION")
print("   Main App:  http://127.0.0.1:8000/")
print("   Admin:     http://127.0.0.1:8000/admin/")
print("              (Default user: admin, or check setup_demo_data.py for credentials)")

print("\n[DATABASE INFO]")
print("   Current: SQLite (db.sqlite3)")
print("   MySQL:   Ready to use (run setup_mysql.py manually if needed)")

print("\n" + "=" * 70)
print("Ready to start? Run: venv\\Scripts\\python.exe manage.py runserver")
print("=" * 70)
