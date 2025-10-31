#!/usr/bin/env python3
"""
Test script for Multi-API C Code Generator
This script tests the basic functionality without making actual API calls
"""

import os
import sys
from unittest.mock import Mock, patch
import json

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from c_code_generator import CCodeGenerator
from config import Config, APIProvider

def test_config_validation():
    """Test configuration validation"""
    print("Testing configuration validation...")
    
    # Test that we have available providers
    available = Config.get_available_providers()
    assert len(available) > 0, "No API providers configured"
    
    # Test API key retrieval
    for provider in available:
        api_key = Config.get_api_key(provider)
        assert api_key is not None, f"No API key for {provider.value}"
    
    print("[PASS] Configuration validation test passed")

def test_code_cleaning():
    """Test the code cleaning functionality"""
    print("Testing code cleaning functionality...")
    
    generator = CCodeGenerator()
    
    # Test markdown removal
    test_code_with_markdown = """```c
#include <stdio.h>
int main() {
    printf("Hello World!");
    return 0;
}
```"""
    
    cleaned = generator._clean_code_output(test_code_with_markdown)
    expected = """#include <stdio.h>
int main() {
    printf("Hello World!");
    return 0;
}"""
    
    assert cleaned == expected, "Markdown cleaning failed"
    print("[PASS] Code cleaning test passed")

def test_file_saving():
    """Test file saving functionality"""
    print("Testing file saving functionality...")
    
    generator = CCodeGenerator()
    
    test_code = """#include <stdio.h>
int main() {
    printf("Test code");
    return 0;
}"""
    
    test_filename = "test_output.c"
    
    try:
        saved_file = generator.save_code_to_file(test_code, test_filename)
        assert saved_file == test_filename, "File saving returned wrong filename"
        
        # Verify file was created and contains correct content
        with open(test_filename, 'r') as f:
            content = f.read()
        
        assert content == test_code, "File content doesn't match"
        
        # Clean up
        os.remove(test_filename)
        print("[PASS] File saving test passed")
        
    except Exception as e:
        print(f"[FAIL] File saving test failed: {e}")

def test_provider_status():
    """Test provider status functionality"""
    print("Testing provider status functionality...")
    
    generator = CCodeGenerator()
    status = generator.get_provider_status()
    
    # Check that status contains all providers
    expected_providers = ['together', 'gemini', 'openrouter', 'openai']
    for provider in expected_providers:
        assert provider in status, f"Missing provider in status: {provider}"
    
    # Check that at least one provider is available
    available_count = sum(1 for info in status.values() if info['available'])
    assert available_count > 0, "No providers available"
    
    print("[PASS] Provider status test passed")

def test_api_integration_mock():
    """Test API integration with mocked responses for different providers"""
    print("Testing API integration (mocked)...")
    
    # Mock response for Together AI / OpenRouter / OpenAI format
    mock_response_chat = Mock()
    mock_response_chat.json.return_value = {
        'choices': [{
            'message': {
                'content': '''```c
#include <stdio.h>
int main() {
    printf("Hello from API!");
    return 0;
}
```'''
            }
        }]
    }
    mock_response_chat.raise_for_status.return_value = None
    
    # Mock response for Gemini format
    mock_response_gemini = Mock()
    mock_response_gemini.json.return_value = {
        'candidates': [{
            'content': {
                'parts': [{
                    'text': '''```c
#include <stdio.h>
int main() {
    printf("Hello from Gemini!");
    return 0;
}
```'''
                }]
            }
        }]
    }
    mock_response_gemini.raise_for_status.return_value = None
    
    def mock_post(url, **kwargs):
        if 'gemini' in url:
            return mock_response_gemini
        else:
            return mock_response_chat
    
    with patch('requests.post', side_effect=mock_post):
        generator = CCodeGenerator()
        result = generator.generate_c_code("Create a hello world program")
        
        # Should get clean C code without markdown
        assert '#include <stdio.h>' in result, "Generated code missing header"
        assert 'printf' in result, "Generated code missing printf"
        assert '```' not in result, "Code cleaning failed - markdown still present"
        
        print("[PASS] API integration test passed")

def test_fallback_mechanism():
    """Test API fallback mechanism"""
    print("Testing fallback mechanism...")
    
    # Mock first API to fail, second to succeed
    mock_response_success = Mock()
    mock_response_success.json.return_value = {
        'choices': [{
            'message': {
                'content': '''#include <stdio.h>
int main() {
    printf("Fallback success!");
    return 0;
}'''
            }
        }]
    }
    mock_response_success.raise_for_status.return_value = None
    
    call_count = 0
    def mock_post_with_failure(url, **kwargs):
        nonlocal call_count
        call_count += 1
        if call_count == 1:
            # First call fails
            raise Exception("API Error")
        else:
            # Second call succeeds
            return mock_response_success
    
    with patch('requests.post', side_effect=mock_post_with_failure):
        generator = CCodeGenerator()
        result = generator.generate_c_code("Create a hello world program")
        
        assert 'Fallback success!' in result, "Fallback mechanism failed"
        assert call_count >= 2, "Fallback was not attempted"
        
        print("[PASS] Fallback mechanism test passed")

def run_all_tests():
    """Run all tests"""
    print("=== Multi-API C Code Generator Tests ===\n")
    
    try:
        test_config_validation()
        test_code_cleaning()
        test_file_saving()
        test_provider_status()
        test_api_integration_mock()
        test_fallback_mechanism()
        
        print("\n[SUCCESS] All tests passed successfully!")
        return True
        
    except Exception as e:
        print(f"\n[ERROR] Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)