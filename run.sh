#!/bin/bash
# Quick Start Guide for Fake News Detection Application

echo "========================================="
echo "  Fake News Detection Application"
echo "  Quick Start Guide"
echo "========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

echo "✓ Python detected"

# Check if we're in the right directory
if [ ! -f "app.py" ]; then
    echo "❌ Please run this script from the project directory"
    echo "   cd /home/abhishek/Projects/fake-news"
    exit 1
fi

echo "✓ Project directory found"
echo ""

# Install dependencies if needed
echo "📦 Checking dependencies..."
python3 -c "import streamlit" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "   Installing requirements..."
    pip install -r requirements.txt --quiet --break-system-packages
    if [ $? -eq 0 ]; then
        echo "   ✓ Dependencies installed"
    else
        echo "   ⚠️  Some dependencies may not have installed. Trying to continue..."
    fi
fi

echo ""
echo "========================================="
echo "  🚀 Starting Application"
echo "========================================="
echo ""
echo "The application will open in your browser at:"
echo "  → http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the application"
echo ""

# Run the application
python3 -m streamlit run app.py
