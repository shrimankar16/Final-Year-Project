@echo off
echo ===============================================================
echo   SCHOLARSHIP FINDER - AI-Powered Recommendation System
echo ===============================================================
echo.
echo Starting the application...
echo.

REM Use system Python instead of venv
set PYTHON_EXE=python

REM Check if Python is installed
%PYTHON_EXE% --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH!
    pause
    exit /b 1
)

echo [1/5] Checking project structure...
if not exist "backend\app.py" (
    echo ERROR: Backend files not found!
    pause
    exit /b 1
)
if not exist "scholarship-finder-app\package.json" (
    echo ERROR: Frontend files not found!
    pause
    exit /b 1
)
if not exist "data\scholarship_model.pkl" (
    echo ERROR: ML model not found in data folder!
    pause
    exit /b 1
)
if not exist "data\master_scholarships_dataset.csv" (
    echo ERROR: Dataset not found in data folder!
    pause
    exit /b 1
)
echo [OK] Project structure verified

echo.
echo [2/5] Installing backend dependencies...
%PYTHON_EXE% -m pip install -q flask flask-cors pandas scikit-learn numpy
if errorlevel 1 (
    echo ERROR: Failed to install backend dependencies!
    pause
    exit /b 1
)
echo [OK] Backend dependencies installed

echo.
echo [3/5] Installing frontend dependencies...
cd scholarship-finder-app
call npm install --silent
if errorlevel 1 (
    echo ERROR: Failed to install frontend dependencies!
    pause
    exit /b 1
)
cd ..
echo [OK] Frontend dependencies installed

echo.
echo [4/5] Starting Flask backend server...
start "Scholarship Finder API" cmd /k "cd backend && %PYTHON_EXE% app.py"
timeout /t 5 >nul

echo [5/5] Starting Vite frontend server...
start "Scholarship Finder UI" cmd /k "cd scholarship-finder-app && npm run dev"

echo.
echo ===============================================================
echo   Application Started Successfully!
echo ===============================================================
echo.
echo   Backend API: http://localhost:5000
echo   Frontend UI: http://localhost:5173
echo.
echo   Press any key to open the application in your browser...
echo ===============================================================
pause >nul

start http://localhost:5173

echo.
echo Application is running!
echo Close the terminal windows to stop the servers.
echo.
pause
