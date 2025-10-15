#!/bin/bash

echo "🌐 Starting Nepali & Sinhala Translation Frontend"
echo "================================================"

echo "📦 Installing dependencies..."
npm install

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed successfully"
echo "🚀 Starting React development server..."
echo ""
echo "The application will open at http://localhost:3000"
echo "Make sure the backend is running on http://localhost:8000"
echo ""

npm start
