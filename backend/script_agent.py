from groq import Groq
import os
from typing import Dict
from dotenv import load_dotenv
from bs4 import BeautifulSoup
import json

load_dotenv()

class ScriptAgent:
    def __init__(self, knowledge_base):
        """Initialize the Selenium script generation agent"""
        self.kb = knowledge_base
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        
    def extract_selectors(self, html_content: str) -> str:
        """Extract relevant HTML selectors for reference"""
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Find all elements with id, name, or class
        selectors = []
        
        for tag in soup.find_all(True):
            if tag.get('id'):
                selectors.append(f"ID: {tag.name}#{tag.get('id')}")
            if tag.get('name'):
                selectors.append(f"NAME: {tag.name}[name='{tag.get('name')}']")
            if tag.get('class'):
                classes = ' '.join(tag.get('class'))
                selectors.append(f"CLASS: {tag.name}.{classes}")
        
        return "\n".join(selectors[:50])  # Limit to first 50 selectors
    
    def generate_script(self, test_case: Dict, html_content: str) -> str:
        """Generate Selenium Python script for a test case"""
        # Extract HTML selectors
        selectors = self.extract_selectors(html_content)
        
        # Get relevant context from knowledge base
        context_query = f"{test_case['feature']} {test_case['test_scenario']}"
        context_docs = self.kb.query(context_query, n_results=3)
        
        context = "\n\n".join([
            f"[Source: {doc['metadata']['source']}]\n{doc['content']}"
            for doc in context_docs
        ])
        
        # Create prompt for LLM
        prompt = f"""You are an expert Selenium test automation engineer. Generate a complete, runnable Python Selenium script for the following test case.

TEST CASE:
{json.dumps(test_case, indent=2)}

RELEVANT DOCUMENTATION:
{context}

AVAILABLE HTML SELECTORS:
{selectors}

Generate a complete Python Selenium script that:
1. Uses proper WebDriver initialization with ChromeDriver
2. Uses explicit waits (WebDriverWait) instead of sleep
3. Uses the correct selectors from the HTML (prefer IDs, then names, then CSS selectors)
4. Includes proper error handling with try-except blocks
5. Has clear comments explaining each step
6. Implements all test steps from the test case
7. Verifies the expected result
8. Properly closes the browser in a finally block

IMPORTANT:
- Make the script fully executable (no placeholders)
- Use actual file paths or URLs (assume checkout.html is at ./checkout.html or file:///path/to/checkout.html)
- Include all necessary imports
- Add assertions to verify expected results
- Handle waits properly for dynamic elements

Generate ONLY the Python code, no explanations before or after."""

        # Call LLM
        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=2000
        )
        
        script = response.choices[0].message.content
        
        # Clean up the script (remove markdown code blocks if present)
        if '```python' in script:
            script = script.split('```python')[1].split('```')[0].strip()
        elif '```' in script:
            script = script.split('```')[1].split('```')[0].strip()
        
        return script