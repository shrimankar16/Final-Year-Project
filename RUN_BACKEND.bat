@echo off
cls
echo ============================================================
echo   SCHOLARSHIP FINDER - Backend Server
echo ============================================================
echo.
echo Installing dependencies...
python -m pip install -q flask flask-cors pandas scikit-learn numpy

echo.
echo Starting backend server...
echo.
echo Keep this window open!
echo Backend will run on: http://localhost:5000
echo.
echo ============================================================
echo.

cd backend
python app.py
