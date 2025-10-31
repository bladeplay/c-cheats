#!/usr/bin/env python3
"""
API Test for C Code Generator
Tests actual API calls to verify the keys and request formats work
"""

import requests
import json
from config import Config, APIProvider

def test_together_api():
    """Test Together AI API with actual request"""
    print("Testing Together AI API...")
    
    api_key = Config.get_api_key(APIProvider.TOGETHER)
    config = Config.get_api_config(APIProvider.TOGETHER)
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": config['model'],
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Write a simple hello world program in C"}
        ],
        "max_tokens": 150,
        "temperature": 0.3
    }
    
    try:
        response = requests.post(config['url'], headers=headers, json=payload, timeout=30)
        print(f"   Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            content = data['choices'][0]['message']['content']
            print(f"   [SUCCESS] Response received: {content[:100]}...")
            return True
        else:
            print(f"   [ERROR] Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"   [ERROR] Exception: {e}")
        return False

def test_openrouter_api():
    """Test OpenRouter API with actual request"""
    print("\nTesting OpenRouter API...")
    
    api_key = Config.get_api_key(APIProvider.OPENROUTER)
    config = Config.get_api_config(APIProvider.OPENROUTER)
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/your-repo",  # Required by OpenRouter
        "X-Title": "C Code Generator"  # Optional but recommended
    }
    
    payload = {
        "model": "microsoft/wizardlm-2-8x22b",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Write a simple hello world program in C"}
        ],
        "max_tokens": 150,
        "temperature": 0.3
    }
    
    try:
        response = requests.post(config['url'], headers=headers, json=payload, timeout=30)
        print(f"   Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            content = data['choices'][0]['message']['content']
            print(f"   [SUCCESS] Response received: {content[:100]}...")
            return True
        else:
            print(f"   [ERROR] Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"   [ERROR] Exception: {e}")
        return False

def test_gemini_api():
    """Test Google Gemini API with actual request"""
    print("\nTesting Google Gemini API...")
    
    api_key = Config.get_api_key(APIProvider.GEMINI)
    config = Config.get_api_config(APIProvider.GEMINI)
    
    url = f"{config['url']}?key={api_key}"
    
    payload = {
        "contents": [{
            "parts": [{
                "text": "Write a simple hello world program in C"
            }]
        }],
        "generationConfig": {
            "temperature": 0.3,
            "maxOutputTokens": 150
        }
    }
    
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        print(f"   Status Code: {response.status_code}")
        print(f"   Model: {config['model']}")
        
        if response.status_code == 200:
            data = response.json()
            content = data['candidates'][0]['content']['parts'][0]['text']
            print(f"   [SUCCESS] Response received: {content[:100]}...")
            return True
        else:
            print(f"   [ERROR] Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"   [ERROR] Exception: {e}")
        return False

def main():
    """Run API tests"""
    print("=== API Functionality Test ===")
    print("Testing actual API calls with configured keys...")
    print()
    
    results = {}
    
    # Test each API
    results['together'] = test_together_api()
    results['openrouter'] = test_openrouter_api()
    results['gemini'] = test_gemini_api()
    
    # Summary
    print("\n" + "="*50)
    print("API TEST SUMMARY:")
    print("="*50)
    
    working_apis = []
    for api, success in results.items():
        status = "[OK]" if success else "[FAILED]"
        print(f"{api.upper()}: {status}")
        if success:
            working_apis.append(api)
    
    print(f"\nWorking APIs: {len(working_apis)}/3")
    
    if working_apis:
        print(f"[SUCCESS] At least one API is working: {', '.join(working_apis)}")
        print("The C Code Generator should work with these APIs.")
    else:
        print("[ERROR] No APIs are working.")
        print("Check API keys and request formats.")
        
        print("\nPossible issues:")
        print("- API keys may be invalid or expired")
        print("- Request format may be incorrect")
        print("- APIs may have changed their endpoints")
        print("- Rate limits may be exceeded")

if __name__ == "__main__":
    main()