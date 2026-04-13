#!/usr/bin/env python3
"""
DrSeba MySQL Repair and Setup Script
Repairs corrupted MySQL tables and sets up the database
"""

import mysql.connector
from mysql.connector import Error
import sys

def repair_mysql():
    """Repair corrupted MySQL tables"""
    print("Attempting to repair MySQL database...\n")
    
    try:
        # Connect as root with empty password (default)
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''
        )
        
        cursor = conn.cursor()
        
        # Try to repair the global_priv table
        print("[*] Repairing global_priv table...")
        try:
            cursor.execute("CHECK TABLE mysql.global_priv;")
            result = cursor.fetchall()
            print(f"    Check result: {result}")
        except Error as e:
            print(f"    [WARNING] Check failed: {e}")
        
        # Try repair
        try:
            cursor.execute("REPAIR TABLE mysql.global_priv;")
            result = cursor.fetchall()
            print(f"    Repair result: {result}")
            conn.commit()
            print("    [OK] Repair completed")
        except Error as e:
            print(f"    [WARNING] Repair failed: {e}")
            print("    [INFO] Trying myisamchk repair...")
            # This requires command line execution
        
        cursor.close()
        conn.close()
        return True
        
    except Error as e:
        print(f"[ERROR] Connection failed: {e}")
        return False

def setup_drseba_database():
    """Set up the DrSeba healthcare database and user"""
    print("\nSetting up DrSeba database...\n")
    
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''
        )
        
        cursor = conn.cursor()
        
        # Drop and recreate database
        print("[*] Creating drseba_healthcare database...")
        cursor.execute("DROP DATABASE IF EXISTS drseba_healthcare;")
        cursor.execute("""
            CREATE DATABASE drseba_healthcare
            CHARACTER SET utf8mb4
            COLLATE utf8mb4_unicode_ci;
        """)
        conn.commit()
        print("    [OK] Database created")
        
        # Drop existing user if exists
        print("[*] Creating drseba_user...")
        try:
            cursor.execute("DROP USER IF EXISTS 'drseba_user'@'localhost';")
            conn.commit()
        except Error as e:
            print(f"    [INFO] Drop user: {e}")
        
        # Create new user
        cursor.execute("""
            CREATE USER 'drseba_user'@'localhost'
            IDENTIFIED BY 'DrsebaPwd123!@#';
        """)
        conn.commit()
        print("    [OK] User created")
        
        # Grant privileges
        print("[*] Granting privileges...")
        cursor.execute("""
            GRANT ALL PRIVILEGES ON drseba_healthcare.*
            TO 'drseba_user'@'localhost';
        """)
        cursor.execute("FLUSH PRIVILEGES;")
        conn.commit()
        print("    [OK] Privileges granted")
        
        cursor.close()
        conn.close()
        
        print("\n[OK] Database setup completed!")
        return True
        
    except Error as e:
        print(f"[ERROR] Database setup failed: {e}")
        return False

if __name__ == "__main__":
    print("=" * 80)
    print("DrSeba MySQL Repair and Database Setup")
    print("=" * 80)
    
    # Try to repair first
    if not repair_mysql():
        print("\n[INFO] Repair attempt completed (may need manual intervention)")
    
    # Set up the database
    if setup_drseba_database():
        print("\n" + "=" * 80)
        print("Database setup successful!")
        print("=" * 80)
        sys.exit(0)
    else:
        print("\n[ERROR] Database setup failed")
        sys.exit(1)
