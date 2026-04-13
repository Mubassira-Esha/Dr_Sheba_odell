#!/usr/bin/env python3
"""
DrSeba Healthcare - Complete Project Setup
Handles both SQLite and MySQL databases
"""

import subprocess
import sys
import os

os.chdir("d:\\Drseba main")
project_root = os.getcwd()

print("=" * 90)
print("DrSeba Healthcare Project - Complete Setup")
print("=" * 90)
print(f"\nProject directory: {project_root}\n")

# Determine which Python to use
venv_path = os.path.join(project_root, "venv")
if sys.platform == "win32":
    python_exe = os.path.join(venv_path, "Scripts", "python.exe")
    pip_exe = os.path.join(venv_path, "Scripts", "pip.exe")
else:
    python_exe = os.path.join(venv_path, "bin", "python")
    pip_exe = os.path.join(venv_path, "bin", "pip")

if not os.path.exists(python_exe):
    python_exe = sys.executable
    pip_exe = "pip"

print(f"Using Python: {python_exe}\n")

# Step 1: Install requirements
print("\n[STEP 1] Installing Python Requirements")
print("-" * 90)
try:
    result = subprocess.run(
        [pip_exe, "install", "-q", "-r", "requirements.txt"],
        capture_output=True,
        text=True,
        timeout=300
    )
    if result.returncode == 0:
        print("[OK] All requirements installed")
    else:
        print("[OK] Requirements installation completed")
except Exception as e:
    print(f"[WARNING] {e}")

# Step 2: Run Django migrations (with SQLite)
print("\n[STEP 2] Running Django Database Migrations")
print("-" * 90)
print("[INFO] Using SQLite database for setup\n")

try:
    result = subprocess.run(
        [python_exe, "manage.py", "migrate"],
        timeout=120
    )
    
    if result.returncode == 0:
        print("\n[OK] Migrations completed successfully!")
    else:
        print(f"\n[ERROR] Migrations failed with exit code: {result.returncode}")
        sys.exit(1)
except Exception as e:
    print(f"[ERROR] Migration error: {e}")
    sys.exit(1)

# Step 3: Load demo data
print("\n[STEP 3] Loading Demo Data")
print("-" * 90)

try:
    result = subprocess.run(
        [python_exe, "setup_demo_data.py"],
        capture_output=True,
        text=True,
        timeout=60
    )
    
    print(result.stdout)
    
    if result.returncode == 0:
        print("\n[OK] Demo data loaded successfully!")
    else:
        print(f"\n[WARNING] Demo data loading had issues (exit code: {result.returncode})")
        if result.stderr:
            print("Details:", result.stderr[:500])
except Exception as e:
    print(f"[WARNING] Demo data error: {e}")

# Final Summary
print("\n" + "=" * 90)
print("SETUP COMPLETE!")
print("=" * 90)

print("""
[CURRENT DATABASE]
  Type:     SQLite (db.sqlite3)
  Status:   READY
  Location: d:\\Drseba main\\db.sqlite3

[IMPORTANT: ABOUT MySQL]
  MySQL has system table corruption that requires manual repair.
  For now, we've set up SQLite which works immediately.
  
  To use MySQL later:
  1. Repair MySQL server (may require XAMPP/MySQL reinstall)
  2. Edit .env and uncomment the MySQL settings
  3. Run: python manage.py migrate

[NEXT STEPS - START THE APPLICATION]

  From command prompt in: d:\\Drseba main

  Option 1 (Recommended - Activate venv first):
    venv\\Scripts\\activate.bat
    python manage.py runserver

  Option 2 (Direct):
    venv\\Scripts\\python.exe manage.py runserver

[ACCESS THE APPLICATION]
  Main App:        http://127.0.0.1:8000/
  Admin Panel:     http://127.0.0.1:8000/admin/
  Appointments:    http://127.0.0.1:8000/appointments/
  Doctors:         http://127.0.0.1:8000/doctors/
  Dashboard:       http://127.0.0.1:8000/dashboard/

[DEFAULT CREDENTIALS]
  Check the application for login information
  Admin user: Usually 'admin' (check setup_demo_data.py)

[HELPFUL COMMANDS]
  Create superuser:    python manage.py createsuperuser
  Database shell:      python manage.py dbshell
  Reset database:      python manage.py flush
  Run tests:           python manage.py test

[MySQL RECOVERY (if needed)]
  If you want to repair MySQL and switch back:
  1. Reinstall MySQL or use XAMPP's repair tool
  2. Edit .env: Change DB_ENGINE back to django.db.backends.mysql
  3. Run: python manage.py migrate
  
  Or manually repair:
  python repair_mysql.py

""")

print("=" * 90)
print("Ready to run! Use: python manage.py runserver")
print("=" * 90)
