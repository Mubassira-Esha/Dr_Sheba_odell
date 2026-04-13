#!/usr/bin/env python3
"""
DrSeba Healthcare Project - Complete MySQL Setup with Database Creation
This script handles the full MySQL database setup including user creation
"""

import os
import sys
import subprocess
import time

def run_command(cmd, description, timeout=60):
    """Run a command and print output"""
    try:
        print(f"  > {description}...")
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        if result.stdout:
            print(result.stdout)
        if result.stderr and result.returncode != 0:
            print("  ERROR:", result.stderr)
        return result.returncode == 0, result
    except subprocess.TimeoutExpired:
        print(f"  [WARNING] Timeout after {timeout}s")
        return False, None
    except Exception as e:
        print(f"  [ERROR] {e}")
        return False, None

os.chdir("d:\\Drseba main")
project_root = os.getcwd()

print("=" * 80)
print("DrSeba Healthcare - Complete MySQL Setup")
print("=" * 80)
print(f"\nProject: {project_root}\n")

# Step 1: Create MySQL Database and User Directly
print("\n[STEP 1] Setting Up MySQL Database and User")
print("-" * 80)

# MySQL root password attempts
mysql_passwords = ['', 'root', 'password', 'mysql', 'DrsebaPwd123!@#', 'Mafia666']
mysql_root_pass = None
mysql_connected = False

print("Attempting to connect to MySQL server as root...")
for idx, pwd in enumerate(mysql_passwords, 1):
    try:
        # Try to connect with mysql command line
        cmd = [
            'mysql',
            '-h', 'localhost',
            '-u', 'root',
        ]
        if pwd:
            cmd.append(f'-p{pwd}')
        cmd.append('-e')
        cmd.append('SELECT VERSION();')
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.returncode == 0:
            mysql_root_pass = pwd
            mysql_connected = True
            pwd_display = f"'{pwd}'" if pwd else "(empty)"
            print(f"  [OK] Connected with password: {pwd_display}")
            break
    except FileNotFoundError:
        print("  [!] MySQL command-line client not found")
        break
    except Exception as e:
        continue

if not mysql_connected:
    print("  [WARNING] Could not connect to MySQL directly")
    print("  Will use Python mysql.connector instead...")
    
    # Try Python mysql.connector
    try:
        import mysql.connector
        from mysql.connector import Error
        
        for idx, pwd in enumerate(mysql_passwords, 1):
            try:
                conn = mysql.connector.connect(
                    host='localhost',
                    user='root',
                    password=pwd
                )
                if conn.is_connected():
                    mysql_root_pass = pwd
                    mysql_connected = True
                    pwd_display = f"'{pwd}'" if pwd else "(empty)"
                    print(f"  [OK] Connected with password: {pwd_display}")
                    conn.close()
                    break
            except Error:
                continue
    except ImportError:
        print("  [ERROR] mysql.connector not found!")
        print("  Please install: pip install mysql-connector-python")
        sys.exit(1)

if not mysql_connected:
    print("  [ERROR] Could not connect to MySQL with any credentials")
    print("\n  MySQL Connection Failed. Options:")
    print("    1. Start MySQL service:")
    print("       Windows: net start MySQL80 (or MySQL57)")
    print("    2. Check MySQL root password")
    print("    3. Ensure MySQL is installed and running")
    print("\n  You can still use SQLite in the meantime:")
    print("    - Edit .env and set: DB_ENGINE=django.db.backends.sqlite3")
    sys.exit(1)

# Now create database and user
print("\n  Creating database and user...")

try:
    import mysql.connector
    from mysql.connector import Error
    
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password=mysql_root_pass
    )
    
    cursor = conn.cursor()
    
    # Create database
    print("    > Creating database 'drseba_healthcare'...")
    cursor.execute("DROP DATABASE IF EXISTS drseba_healthcare;")
    cursor.execute("""
        CREATE DATABASE drseba_healthcare
        CHARACTER SET utf8mb4
        COLLATE utf8mb4_unicode_ci;
    """)
    conn.commit()
    print("      [OK] Database created")
    
    # Create user and grant privileges
    print("    > Creating user 'drseba_user'...")
    cursor.execute("DROP USER IF EXISTS 'drseba_user'@'localhost';")
    cursor.execute("""
        CREATE USER 'drseba_user'@'localhost'
        IDENTIFIED BY 'DrsebaPwd123!@#';
    """)
    conn.commit()
    print("      [OK] User created")
    
    # Grant privileges
    print("    > Granting privileges...")
    cursor.execute("""
        GRANT ALL PRIVILEGES ON drseba_healthcare.*
        TO 'drseba_user'@'localhost';
    """)
    cursor.execute("FLUSH PRIVILEGES;")
    conn.commit()
    print("      [OK] Privileges granted")
    
    cursor.close()
    conn.close()
    
    print("\n  [OK] MySQL database and user setup complete!")
    
except Exception as e:
    print(f"\n  [ERROR] MySQL setup failed: {e}")
    sys.exit(1)

# Step 2: Install Python requirements
print("\n[STEP 2] Installing Python Requirements")
print("-" * 80)

venv_path = os.path.join(project_root, "venv")
if sys.platform == "win32":
    python_exe = os.path.join(venv_path, "Scripts", "python.exe")
    pip_exe = os.path.join(venv_path, "Scripts", "pip.exe")
else:
    python_exe = os.path.join(venv_path, "bin", "python")
    pip_exe = os.path.join(venv_path, "bin", "pip")

if not os.path.exists(python_exe):
    python_exe = sys.executable
    pip_exe = sys.executable.replace('python.exe', 'pip.exe') if 'python.exe' in sys.executable else sys.executable

success, _ = run_command(
    [pip_exe, "install", "-q", "-r", "requirements.txt"],
    "Installing requirements",
    timeout=300
)

if success:
    print("  [OK] Requirements installed")
else:
    print("  [WARNING] Requirements installation had warnings")

# Step 3: Run Django migrations
print("\n[STEP 3] Running Django Database Migrations")
print("-" * 80)

success, result = run_command(
    [python_exe, "manage.py", "migrate"],
    "Applying migrations to drseba_healthcare database",
    timeout=120
)

if success:
    print("  [OK] Migrations completed successfully")
else:
    print("  [ERROR] Migrations failed!")
    if result and result.stderr:
        print("\n  Full error output:")
        print(result.stderr)
    sys.exit(1)

# Step 4: Load demo data
print("\n[STEP 4] Loading Demo Data")
print("-" * 80)

if os.path.exists("setup_demo_data.py"):
    success, result = run_command(
        [python_exe, "setup_demo_data.py"],
        "Loading demo appointments and users",
        timeout=60
    )
    
    if success:
        print("  [OK] Demo data loaded")
    else:
        print("  [WARNING] Demo data loading had issues but migrations succeeded")
else:
    print("  [!] setup_demo_data.py not found, skipping demo data")

# Summary
print("\n" + "=" * 80)
print("MYSQL SETUP COMPLETE!")
print("=" * 80)

print("""
[DATABASE INFORMATION]
  Host:     localhost
  Database: drseba_healthcare
  User:     drseba_user
  Password: DrsebaPwd123!@#
  Port:     3306

[NEXT STEPS - Start the Development Server]

  Option 1 (Activate venv first):
    venv\\Scripts\\activate.bat
    python manage.py runserver

  Option 2 (Direct):
    venv\\Scripts\\python.exe manage.py runserver

[ACCESS THE APPLICATION]
  Main App:  http://127.0.0.1:8000/
  Admin:     http://127.0.0.1:8000/admin/

[VERIFY SETUP]
  To verify MySQL is working, you can run:
    venv\\Scripts\\python.exe manage.py dbshell
""")

print("=" * 80)
print("Ready to start the server!")
print("=" * 80)
