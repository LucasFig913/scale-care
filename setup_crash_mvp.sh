#!/bin/bash
# setup_crash_mvp.sh
# Run this to get started IMMEDIATELY

set -e

echo "🚀 ScaleCare - CRASH MVP Setup (24h)"
echo "========================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Install Python 3.9+ first."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"
echo ""

# Create structure
echo "📁 Creating folders..."
mkdir -p scale-care/backend
mkdir -p scale-care/frontend
cd scale-care/backend

# Virtual env
echo "🐍 Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Dependencies
echo "📦 Installing dependencies..."
pip install --upgrade pip > /dev/null 2>&1
pip install fastapi==0.100.0 uvicorn==0.23.0 ortools==9.7.2996 sqlalchemy==2.0.19 pydantic==2.0.0

# Create files (will be created separately)
echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Copy backend files: main.py, models.py, database.py, solver.py"
echo "2. Copy frontend: index.html to frontend/"
echo "3. Run backend: source venv/bin/activate && python main.py"
echo "4. Run frontend: cd frontend && python -m http.server 8001"
echo "5. Open browser: http://localhost:8001"
echo ""
echo "⏰ You have ~20 hours. Let's go! 🚀"
