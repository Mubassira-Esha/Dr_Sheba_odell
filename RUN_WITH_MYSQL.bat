@echo off
REM DrSeba Healthcare Platform - Run with MySQL
REM This batch file sets up and runs the project with MySQL

cd /d "d:\Drseba main"

echo ============================================================
echo 🏥 DrSeba Healthcare Platform - MySQL Setup & Run
echo ============================================================

REM Check if virtual environment exists
if not exist "venv\Scripts\python.exe" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

echo.
echo ============================================================
echo Step 1: Installing dependencies...
echo ============================================================
pip install -q -r requirements.txt

echo.
echo ============================================================
echo Step 2: Setting up MySQL database...
echo ============================================================
python setup_mysql.py

echo.
echo ============================================================
echo Step 3: Running database migrations...
echo ============================================================
python manage.py migrate

echo.
echo ============================================================
echo Step 4: Loading demo data...
echo ============================================================
if exist "setup_demo_data.py" (
    python setup_demo_data.py
)

echo.
echo ============================================================
echo Step 5: Collecting static files...
echo ============================================================
python manage.py collectstatic --noinput

echo.
echo ============================================================
echo ✅ Setup Complete! Starting Development Server...
echo ============================================================
echo.
echo 🌐 Server will be available at:
echo    - Main: http://127.0.0.1:8000/
echo    - Admin: http://127.0.0.1:8000/admin/
echo.
echo To stop the server: Press Ctrl+C
echo.
echo ============================================================
echo.

REM Start the development server
python manage.py runserver

pause
