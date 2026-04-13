@echo off
REM DrSeba Healthcare Project Setup Script
REM This script sets up the Django project with MySQL database

cd /d "d:\Drseba main"

echo.
echo ========================================
echo DrSeba Healthcare Setup Starting...
echo ========================================
echo.

REM Step 1: Check MySQL service
echo Step 1: Checking MySQL service...
sc query MySQL80 >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ MySQL service found
    sc query MySQL80 | find "RUNNING" >nul
    if %errorlevel% equ 0 (
        echo ✓ MySQL service is running
    ) else (
        echo ! MySQL service is stopped, starting it...
        net start MySQL80
    )
) else (
    echo ! MySQL80 service not found, checking for MySQL57...
    sc query MySQL57 >nul 2>&1
    if %errorlevel% equ 0 (
        echo ✓ MySQL57 service found
        net start MySQL57
    ) else (
        echo ! MySQL service not found on system
        echo Please ensure MySQL is installed and running
    )
)

REM Step 2: Activate virtual environment
echo.
echo Step 2: Activating Python virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ✗ Failed to activate virtual environment
    pause
    exit /b 1
)
echo ✓ Virtual environment activated

REM Step 3: Run MySQL setup script
echo.
echo Step 3: Running MySQL setup script...
python setup_mysql.py
if %errorlevel% neq 0 (
    echo ! MySQL setup script completed with errors (exit code: %errorlevel%)
    REM Don't exit here, continue to migrations
)

REM Step 4: Run migrations
echo.
echo Step 4: Running Django migrations...
python manage.py migrate
if %errorlevel% neq 0 (
    echo ✗ Migrations failed
    pause
    exit /b 1
)
echo ✓ Migrations completed

REM Step 5: Load demo data
echo.
echo Step 5: Loading demo data...
python setup_demo_data.py
if %errorlevel% neq 0 (
    echo ! Demo data setup completed with warnings (exit code: %errorlevel%)
)
echo ✓ Demo data loading attempted

REM Step 6: Start development server
echo.
echo ========================================
echo Step 6: Starting development server...
echo ========================================
echo.
echo The server will start on http://127.0.0.1:8000/
echo Press Ctrl+C to stop the server
echo.
python manage.py runserver

pause
