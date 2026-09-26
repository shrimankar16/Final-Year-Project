@echo off
cls
echo ============================================================
echo   SCHOLARSHIP FINDER - Backend Server
echo ============================================================
echo.
echo Installing dependencies...
C:\Users\Shrijay\AppData\Local\Programs\Python\Python314\python.exe -m pip install -q flask flask-cors pandas scikit-learn numpy

echo.
echo Starting backend server...
echo.
echo Keep this window open!
echo Backend will run on: http://localhost:5000
echo.
echo ============================================================
echo.

cd backend
C:\Users\Shrijay\AppData\Local\Programs\Python\Python314\python.exe app.py
