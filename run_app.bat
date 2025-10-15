@echo off
echo Starting Nepali & Sinhala Translation App
echo ========================================

echo Starting Backend Server...
start "Backend" cmd /k "cd backend && python main_simple.py"

timeout /t 3 /nobreak >nul

echo Starting Frontend Server...
start "Frontend" cmd /k "npm start"

echo.
echo Both servers are starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo The application will open in your browser automatically.
echo.
pause
