# 🤖 Autonomous QA Agent - Test Case & Selenium Script Generator

An intelligent, AI-powered QA testing system that generates test cases and Selenium scripts from project documentation using RAG (Retrieval Augmented Generation) and LLM technology.

## 📋 Table of Contents
- [Features](#features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [API Documentation](#api-documentation)
- [Support Documents](#support-documents)
- [Demo](#demo)
- [Troubleshooting](#troubleshooting)

## ✨ Features

- **📚 Knowledge Base Construction**: Ingest multiple document formats (MD, TXT, JSON, PDF, HTML)
- **🧠 RAG-Based Retrieval**: Uses vector database (ChromaDB) with semantic search
- **🤖 AI-Powered Test Generation**: Generates comprehensive test cases grounded in documentation
- **⚙️ Selenium Script Generation**: Creates executable Python Selenium scripts
- **🎨 Intuitive UI**: Clean Streamlit interface for easy interaction
- **⚡ Fast API Backend**: High-performance FastAPI REST API
- **🔍 No Hallucinations**: All test cases strictly based on provided documents

## 🏗️ Architecture

```
┌─────────────────┐
│  Streamlit UI   │
│   (Frontend)    │
└────────┬────────┘
         │ HTTP Requests
         ↓
┌─────────────────┐
│   FastAPI       │
│   (Backend)     │
└────────┬────────┘
         │
    ┌────┴────┬──────────────┬─────────────┐
    ↓         ↓              ↓             ↓
┌────────┐ ┌─────────┐  ┌──────────┐  ┌──────┐
│ChromaDB│ │ Groq    │  │Sentence  │  │ BS4  │
│        │ │ LLM API │  │Transform.│  │Parser│
└────────┘ └─────────┘  └──────────┘  └──────┘
```

## 📦 Prerequisites

- **Python**: 3.9 or higher
- **pip**: Latest version
- **Git**: For cloning repository
- **ChromeDriver**: For running generated Selenium scripts (optional)
- **Groq API Key**: Free from [console.groq.com](https://console.groq.com)

## 🚀 Installation

### Step 1: Clone or Create Project

```bash
# Create project directory
mkdir qa-agent-project
cd qa-agent-project

# Create folder structure
mkdir -p backend frontend support_docs assets generated_scripts
```

### Step 2: Set Up Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

Create `backend/requirements.txt` with the provided content, then:

```bash
pip install -r backend/requirements.txt
```

### Step 4: Create All Project Files

Copy all the provided files to their respective directories:
- Backend files → `backend/`
- Frontend files → `frontend/`
- Support docs → `support_docs/`
- HTML file → `assets/`

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Groq API Key (get from console.groq.com)
GROQ_API_KEY=your_groq_api_key_here

# Optional configurations
CHROMA_DB_PATH=./chroma_db
API_PORT=8000
```

### Getting Groq API Key

1. Visit [console.groq.com](https://console.groq.com)
2. Sign up for free account
3. Navigate to API Keys section
4. Create new API key
5. Copy and paste into `.env` file

## 🎯 Usage

### Starting the Application

#### Terminal 1: Start Backend Server

```bash
cd backend
uvicorn app:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

#### Terminal 2: Start Streamlit Frontend

```bash
cd frontend
streamlit run streamlit_app.py
```

Your browser should automatically open to `http://localhost:8501`

### Using the Application

#### 1. **Upload Documents & Build Knowledge Base** (Tab 1)

- Upload support documents (product_specs.md, ui_ux_guide.txt, api_endpoints.json)
- Upload checkout.html
- Click "🔨 Build Knowledge Base"
- Wait for success message

#### 2. **Generate Test Cases** (Tab 2)

- Enter a query like:
  - "Generate all positive and negative test cases for the discount code feature"
  - "Create test cases for form validation"
  - "Generate tests for the shopping cart functionality"
- Click "🧪 Generate Test Cases"
- Review generated test cases in expandable cards

#### 3. **Generate Selenium Scripts** (Tab 3)

- Select a test case from the dropdown
- Click "⚙️ Generate Selenium Script"
- Copy or download the generated Python script
- Run the script: `python test_script.py`

## 📁 Project Structure

```
qa-agent-project/
│
├── backend/
│   ├── app.py                    # FastAPI main application
│   ├── knowledge_base.py         # Vector DB & RAG logic
│   ├── test_case_agent.py        # Test case generation
│   ├── script_agent.py           # Selenium script generation
│   └── requirements.txt          # Python dependencies
│
├── frontend/
│   └── streamlit_app.py          # Streamlit UI
│
├── support_docs/
│   ├── product_specs.md          # Product specifications
│   ├── ui_ux_guide.txt          # UI/UX guidelines
│   └── api_endpoints.json        # API documentation
│
├── assets/
│   └── checkout.html             # Target web page
│
├── generated_scripts/            # Output directory for scripts
│
├── chroma_db/                    # Vector database storage
│
├── .env                          # Environment variables
├── .gitignore                    # Git ignore file
└── README.md                     # This file
```

## 🔌 API Documentation

### Endpoints

#### `POST /build-knowledge-base`
Build the vector database from documents.

**Request:**
```json
{
  "html_content": "string",
  "documents": [
    {
      "filename": "string",
      "content": "string",
      "type": "string"
    }
  ]
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Knowledge base built successfully",
  "documents_processed": 4
}
```

#### `POST /generate-test-cases`
Generate test cases based on query.

**Request:**
```json
{
  "query": "Generate test cases for discount code feature"
}
```

**Response:**
```json
{
  "status": "success",
  "test_cases": [
    {
      "test_id": "TC-001",
      "feature": "Discount Code",
      "test_scenario": "Apply valid discount code",
      "test_type": "positive",
      "preconditions": "Cart has items",
      "test_steps": ["Step 1", "Step 2"],
      "expected_result": "Discount applied",
      "grounded_in": "product_specs.md"
    }
  ]
}
```

#### `POST /generate-script`
Generate Selenium script for test case.

**Request:**
```json
{
  "test_case": { /* test case object */ },
  "html_content": "string"
}
```

**Response:**
```json
{
  "status": "success",
  "script": "from selenium import webdriver\n..."
}
```

## 📄 Support Documents

### Included Documents

1. **product_specs.md**
   - Product features and specifications
   - Discount codes (SAVE15, WELCOME10, FREESHIP)
   - Shipping methods and costs
   - Form validation rules
   - Business rules

2. **ui_ux_guide.txt**
   - Color scheme and styling
   - Button specifications
   - Form validation UI
   - Error message formatting
   - Responsive design guidelines

3. **api_endpoints.json**
   - API endpoint documentation
   - Request/response formats
   - Validation rules
   - Error codes

4. **checkout.html**
   - Single-page e-commerce checkout
   - Shopping cart functionality
   - Form validation
   - Discount code application
   - Payment processing

## 🎥 Demo

### Creating a Demo Video

Record a 5-10 minute video showing:

1. **Project Setup** (1 min)
   - Show folder structure
   - Start backend and frontend

2. **Upload & Build KB** (2 min)
   - Upload all 3 support documents
   - Upload checkout.html
   - Build knowledge base

3. **Generate Test Cases** (3 min)
   - Enter query for discount codes
   - Show generated test cases
   - Explain grounding in documents

4. **Generate Script** (2 min)
   - Select a test case
   - Generate Selenium script
   - Show the code
   - Explain key parts

5. **Run Script** (2 min)
   - Run generated script
   - Show browser automation
   - Show test results

## 🐛 Troubleshooting

### Common Issues

#### 1. **Import Errors**
```bash
# Reinstall dependencies
pip install --upgrade -r backend/requirements.txt
```

#### 2. **ChromaDB Errors**
```bash
# Clear and rebuild
rm -rf chroma_db/
# Restart application and rebuild KB
```

#### 3. **Groq API Errors**
- Check API key in `.env` file
- Verify internet connection
- Check API rate limits at console.groq.com

#### 4. **Port Already in Use**
```bash
# Use different port
uvicorn app:app --port 8001
```

#### 5. **Streamlit Not Loading**
```bash
# Clear cache
streamlit cache clear
# Restart
streamlit run streamlit_app.py
```

### Alternative: Using Ollama (Local LLM)

If you prefer not to use Groq API:

1. Install Ollama from [ollama.ai](https://ollama.ai)
2. Pull a model: `ollama pull llama2`
3. Modify `test_case_agent.py` and `script_agent.py` to use Ollama

## 🔄 Development Tips

### Running in Development Mode

```bash
# Backend with auto-reload
uvicorn app:app --reload --port 8000

# Frontend with auto-reload (default)
streamlit run streamlit_app.py
```

### Viewing Logs

- **Backend logs**: Check terminal running uvicorn
- **Frontend logs**: Check terminal running streamlit
- **ChromaDB logs**: Check `chroma_db/` directory

### Testing API Directly

```bash
# Health check
curl http://localhost:8000/health

# Test endpoint
curl -X POST http://localhost:8000/generate-test-cases \
  -H "Content-Type: application/json" \
  -d '{"query": "test discount codes"}'
```

## 📝 License

This project is for educational and assignment purposes.

## 🤝 Contributing

This is an assignment project. Modifications should be documented in your submission.

## 📧 Support

For issues or questions:
1. Check troubleshooting section
2. Review API documentation
3. Check Groq console for API issues
4. Verify all dependencies are installed

---

**Built with ❤️ using FastAPI, Streamlit, ChromaDB, and Groq LLM**