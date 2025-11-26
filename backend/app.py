from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
import json
from knowledge_base import KnowledgeBase
from test_case_agent import TestCaseAgent
from script_agent import ScriptAgent
import uvicorn

app = FastAPI(title="QA Agent API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
kb = KnowledgeBase()
test_agent = TestCaseAgent(kb)
script_agent = ScriptAgent(kb)

# Request/Response Models
class BuildKBRequest(BaseModel):
    html_content: str
    documents: List[dict]

class TestCaseRequest(BaseModel):
    query: str

class ScriptRequest(BaseModel):
    test_case: dict
    html_content: str

# Endpoints
@app.get("/")
async def root():
    return {"message": "QA Agent API is running"}

@app.post("/build-knowledge-base")
async def build_knowledge_base(request: BuildKBRequest):
    """Build the knowledge base from uploaded documents and HTML"""
    try:
        # Process documents
        for doc in request.documents:
            kb.add_document(
                content=doc['content'],
                metadata={
                    'source': doc['filename'],
                    'type': doc['type']
                }
            )
        
        # Process HTML
        kb.add_document(
            content=request.html_content,
            metadata={
                'source': 'checkout.html',
                'type': 'html'
            }
        )
        
        return {
            "status": "success",
            "message": "Knowledge base built successfully",
            "documents_processed": len(request.documents) + 1
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-test-cases")
async def generate_test_cases(request: TestCaseRequest):
    """Generate test cases based on user query"""
    try:
        test_cases = test_agent.generate_test_cases(request.query)
        return {
            "status": "success",
            "test_cases": test_cases
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-script")
async def generate_script(request: ScriptRequest):
    """Generate Selenium script for a test case"""
    try:
        script = script_agent.generate_script(
            test_case=request.test_case,
            html_content=request.html_content
        )
        return {
            "status": "success",
            "script": script
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)