@echo off
REM DrSeba Healthcare Development Server Startup
REM This script activates the virtual environment and starts the Django development server

cd /d "d:\Drseba main"

echo.
echo ============================================================================
echo DrSeba Healthcare Platform - Development Server
echo ============================================================================
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Start the development server
echo Starting server on http://127.0.0.1:8000/
echo.
echo Available endpoints:
echo   - Main App:     http://127.0.0.1:8000/
echo   - Admin:        http://127.0.0.1:8000/admin/
echo   - Appointments: http://127.0.0.1:8000/appointments/
echo   - Doctors:      http://127.0.0.1:8000/doctors/
echo   - Dashboard:    http://127.0.0.1:8000/dashboard/
echo.
echo Press Ctrl+C to stop the server
echo ============================================================================
echo.

python manage.py runserver

pause
