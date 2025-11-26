"""
Utility functions for the QA Agent backend
"""

import os
import json
from typing import List, Dict, Any
from pathlib import Path


def read_file(file_path: str) -> str:
    """
    Read content from a file
    
    Args:
        file_path: Path to the file
        
    Returns:
        File content as string
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


def write_file(file_path: str, content: str) -> None:
    """
    Write content to a file
    
    Args:
        file_path: Path to the file
        content: Content to write
    """
    # Create directory if it doesn't exist
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)


def load_json(file_path: str) -> Dict:
    """
    Load JSON from file
    
    Args:
        file_path: Path to JSON file
        
    Returns:
        Dictionary with JSON data
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_json(file_path: str, data: Dict) -> None:
    """
    Save dictionary to JSON file
    
    Args:
        file_path: Path to save file
        data: Dictionary to save
    """
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)


def validate_test_case(test_case: Dict) -> bool:
    """
    Validate test case structure
    
    Args:
        test_case: Test case dictionary
        
    Returns:
        True if valid, False otherwise
    """
    required_fields = [
        'test_id',
        'feature',
        'test_scenario',
        'test_type',
        'test_steps',
        'expected_result',
        'grounded_in'
    ]
    
    for field in required_fields:
        if field not in test_case:
            return False
    
    return True


def format_test_case_for_display(test_case: Dict) -> str:
    """
    Format test case for readable display
    
    Args:
        test_case: Test case dictionary
        
    Returns:
        Formatted string
    """
    output = []
    output.append(f"Test ID: {test_case.get('test_id', 'N/A')}")
    output.append(f"Feature: {test_case.get('feature', 'N/A')}")
    output.append(f"Test Scenario: {test_case.get('test_scenario', 'N/A')}")
    output.append(f"Type: {test_case.get('test_type', 'N/A')}")
    output.append(f"Preconditions: {test_case.get('preconditions', 'N/A')}")
    output.append("\nTest Steps:")
    
    for i, step in enumerate(test_case.get('test_steps', []), 1):
        output.append(f"  {i}. {step}")
    
    output.append(f"\nExpected Result: {test_case.get('expected_result', 'N/A')}")
    output.append(f"Grounded In: {test_case.get('grounded_in', 'N/A')}")
    
    return "\n".join(output)


def clean_script_output(script: str) -> str:
    """
    Clean up generated script by removing markdown code blocks
    
    Args:
        script: Raw script output
        
    Returns:
        Cleaned script
    """
    # Remove markdown code blocks
    if '```python' in script:
        script = script.split('```python')[1].split('```')[0]
    elif '```' in script:
        script = script.split('```')[1].split('```')[0]
    
    return script.strip()


def get_file_extension(filename: str) -> str:
    """
    Get file extension from filename
    
    Args:
        filename: Name of the file
        
    Returns:
        File extension (lowercase, without dot)
    """
    return Path(filename).suffix.lower().lstrip('.')


def is_supported_document(filename: str) -> bool:
    """
    Check if document type is supported
    
    Args:
        filename: Name of the file
        
    Returns:
        True if supported, False otherwise
    """
    supported_extensions = ['md', 'txt', 'json', 'pdf', 'html', 'htm']
    return get_file_extension(filename) in supported_extensions


def create_directory_if_not_exists(directory: str) -> None:
    """
    Create directory if it doesn't exist
    
    Args:
        directory: Path to directory
    """
    Path(directory).mkdir(parents=True, exist_ok=True)