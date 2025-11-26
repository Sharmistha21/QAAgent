#!/bin/bash

echo "🤖 Autonomous QA Agent - Setup Script"
echo "======================================"
echo ""

# Check Python version
echo "📋 Checking Python version..."
python_version=$(python --version 2>&1 | grep -oP '(?<=Python )\d+\.\d+')
if (( $(echo "$python_version < 3.9" | bc -l) )); then
    echo "❌ Python 3.9 or higher is required. Current version: $python_version"
    exit 1
fi
echo "✅ Python version: $python_version"
echo ""

# Create directory structure
echo "📁 Creating project structure..."
mkdir -p backend
mkdir -p frontend
mkdir -p support_docs
mkdir -p assets
mkdir -p generated_scripts
echo "✅ Directories created"
echo ""

# Create virtual environment
echo "🔧 Creating virtual environment..."
if [ -d "venv" ]; then
    echo "⚠️  Virtual environment already exists"
else
    python -m venv venv
    echo "✅ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "🔌 Activating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi
echo "✅ Virtual environment activated"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
if [ -f "backend/requirements.txt" ]; then
    pip install --upgrade pip
    pip install -r backend/requirements.txt
    echo "✅ Dependencies installed"
else
    echo "❌ requirements.txt not found in backend/"
    echo "Please create backend/requirements.txt first"
    exit 1
fi
echo ""

# Check for .env file
echo "🔑 Checking environment configuration..."
if [ -f ".env" ]; then
    echo "✅ .env file found"
else
    echo "⚠️  .env file not found"
    echo "Creating .env from template..."
    cat > .env << 'EOF'
# Groq API Configuration
GROQ_API_KEY=your_groq_api_key_here

# Database Configuration
CHROMA_DB_PATH=./chroma_db

# API Configuration
API_PORT=8000
EOF
    echo "✅ .env file created"
    echo "⚠️  Please edit .env and add your Groq API key"
fi
echo ""

# Create .gitkeep for generated_scripts
touch generated_scripts/.gitkeep

# Summary
echo "✨ Setup Complete!"
echo ""
echo "📝 Next Steps:"
echo "1. Edit .env and add your Groq API key (get from console.groq.com)"
echo "2. Make sure all project files are in their correct directories:"
echo "   - Backend files → backend/"
echo "   - Frontend files → frontend/"
echo "   - Support docs → support_docs/"
echo "   - HTML file → assets/"
echo ""
echo "🚀 To start the application:"
echo ""
echo "Terminal 1 - Backend:"
echo "  cd backend"
echo "  uvicorn app:app --reload --port 8000"
echo ""
echo "Terminal 2 - Frontend:"
echo "  cd frontend"
echo "  streamlit run streamlit_app.py"
echo ""
echo "Happy Testing! 🎉"