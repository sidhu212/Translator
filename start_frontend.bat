@echo off
echo 🌐 Starting Nepali & Sinhala Translation Frontend
echo ================================================

echo 📦 Installing dependencies...
call npm install

if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo ✅ Dependencies installed successfully
echo 🚀 Starting React development server...
echo.
echo The application will open at http://localhost:3000
echo Make sure the backend is running on http://localhost:8000
echo.

call npm start
