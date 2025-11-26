@echo off
echo.
echo 🤖 Autonomous QA Agent - Setup Script (Windows)
echo ===============================================
echo.

REM Check Python version
echo 📋 Checking Python version...
python --version
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    pause
    exit /b 1
)
echo ✅ Python found
echo.

REM Create directory structure
echo 📁 Creating project structure...
if not exist backend mkdir backend
if not exist frontend mkdir frontend
if not exist support_docs mkdir support_docs
if not exist assets mkdir assets
if not exist generated_scripts mkdir generated_scripts
echo ✅ Directories created
echo.

REM Create virtual environment
echo 🔧 Creating virtual environment...
if exist venv (
    echo ⚠️  Virtual environment already exists
) else (
    python -m venv venv
    echo ✅ Virtual environment created
)
echo.

REM Activate virtual environment
echo 🔌 Activating virtual environment...
call venv\Scripts\activate.bat
echo ✅ Virtual environment activated
echo.

REM Install dependencies
echo 📦 Installing dependencies...
if exist backend\requirements.txt (
    python -m pip install --upgrade pip
    pip install -r backend\requirements.txt
    echo ✅ Dependencies installed
) else (
    echo ❌ requirements.txt not found in backend\
    echo Please create backend\requirements.txt first
    pause
    exit /b 1
)
echo.

REM Check for .env file
echo 🔑 Checking environment configuration...
if exist .env (
    echo ✅ .env file found
) else (
    echo ⚠️  .env file not found
    echo Creating .env from template...
    (
        echo # Groq API Configuration
        echo GROQ_API_KEY=your_groq_api_key_here
        echo.
        echo # Database Configuration
        echo CHROMA_DB_PATH=./chroma_db
        echo.
        echo # API Configuration
        echo API_PORT=8000
    ) > .env
    echo ✅ .env file created
    echo ⚠️  Please edit .env and add your Groq API key
)
echo.

REM Create .gitkeep
type nul > generated_scripts\.gitkeep

REM Summary
echo ✨ Setup Complete!
echo.
echo 📝 Next Steps:
echo 1. Edit .env and add your Groq API key (get from console.groq.com)
echo 2. Make sure all project files are in their correct directories:
echo    - Backend files → backend\
echo    - Frontend files → frontend\
echo    - Support docs → support_docs\
echo    - HTML file → assets\
echo.
echo 🚀 To start the application:
echo.
echo Terminal 1 - Backend:
echo   cd backend
echo   uvicorn app:app --reload --port 8000
echo.
echo Terminal 2 - Frontend:
echo   cd frontend
echo   streamlit run streamlit_app.py
echo.
echo Happy Testing! 🎉
echo.
pause