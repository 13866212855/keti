@echo off
title Running DeepSeek Research Project - Dev Mode
echo Starting the application...

echo.
echo [1/4] Checking Python dependencies...
pip install -r requirements.txt

echo.
echo [2/4] Initializing database...
python init_db.py

echo.
echo [3/4] Starting Flask backend server...
start "Flask Backend" cmd /k "python app.py"

echo.
echo [4/4] Starting Vue.js frontend development server...
start "Vue Frontend" cmd /k "npm run serve"

echo.
echo ========================================
echo   DeepSeek Research Project Started!
echo ========================================
echo.
echo Backend:  http://localhost:5000
echo Frontend: http://localhost:8080
echo Admin:    http://localhost:8080/admin
echo.
echo Admin Login: admin / admin123
echo.
echo Press any key to exit...
pause