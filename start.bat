@echo off
REM Windows startup script for Association AI Intelligence Engine

echo ============================================
echo Association AI Intelligence Engine
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt

REM Initialize project
echo Initializing project...
python init_project.py

REM Start the API
echo.
echo Starting Association AI Intelligence Engine API...
echo API will be available at: http://localhost:8000
echo Documentation available at: http://localhost:8000/docs
echo.

python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload

pause
