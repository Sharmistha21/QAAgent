from groq import Groq
import os
import json
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()

class TestCaseAgent:
    def __init__(self, knowledge_base):
        """Initialize the test case generation agent"""
        self.kb = knowledge_base
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        
    def generate_test_cases(self, query: str) -> List[Dict]:
        """Generate test cases based on user query"""
        # Retrieve relevant context from knowledge base
        context_docs = self.kb.query(query, n_results=5)
        
        # Build context string
        context = "\n\n".join([
            f"[Source: {doc['metadata']['source']}]\n{doc['content']}"
            for doc in context_docs
        ])
        
        # Create prompt for LLM
        prompt = f"""You are an expert QA engineer. Based on the provided documentation, generate comprehensive test cases.

CONTEXT FROM DOCUMENTATION:
{context}

USER REQUEST: {query}

Generate test cases in the following JSON format:
[
  {{
    "test_id": "TC-001",
    "feature": "Feature name",
    "test_scenario": "Clear description of what to test",
    "test_type": "positive/negative",
    "preconditions": "Any setup needed",
    "test_steps": ["Step 1", "Step 2", "Step 3"],
    "expected_result": "What should happen",
    "grounded_in": "source_document.md"
  }}
]

IMPORTANT RULES:
1. Only create test cases based on features mentioned in the documentation
2. Do NOT make up features or functionality
3. Reference the source document for each test case
4. Include both positive and negative test cases where applicable
5. Be specific and detailed in test steps

Generate 3-5 relevant test cases."""

        # Call LLM
        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=2000
        )
        
        # Parse response
        try:
            content = response.choices[0].message.content
            # Extract JSON from response
            start_idx = content.find('[')
            end_idx = content.rfind(']') + 1
            json_str = content[start_idx:end_idx]
            test_cases = json.loads(json_str)
            return test_cases
        except Exception as e:
            print(f"Error parsing test cases: {e}")
            return [{
                "test_id": "TC-ERROR",
                "feature": "Parsing Error",
                "test_scenario": f"Error parsing LLM response: {str(e)}",
                "test_type": "error",
                "preconditions": "",
                "test_steps": [],
                "expected_result": "",
                "grounded_in": "error"
            }]