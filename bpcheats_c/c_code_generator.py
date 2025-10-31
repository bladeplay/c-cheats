#!/usr/bin/env python3
"""
C Code Generator with Multiple API Support
A tool that takes a question as input and generates C code using multiple AI APIs with fallback
"""

import os
import sys
import json
import requests
from typing import Optional, Dict, Any
from config import Config, APIProvider

class CCodeGenerator:
    def __init__(self, preferred_provider: Optional[APIProvider] = None):
        """Initialize the C Code Generator with multiple API support"""
        self.available_providers = Config.get_available_providers()
        
        if not self.available_providers:
            raise ValueError("No API keys configured. Please set at least one API key in environment variables or config.py")
        
        # Set preferred provider or use first available
        if preferred_provider and preferred_provider in self.available_providers:
            self.current_provider = preferred_provider
        else:
            self.current_provider = self.available_providers[0]
        
        print(f"Initialized with {len(self.available_providers)} available API provider(s)")
        print(f"Primary provider: {self.current_provider.value}")
        if len(self.available_providers) > 1:
            fallbacks = [p.value for p in self.available_providers[1:]]
            print(f"Fallback providers: {', '.join(fallbacks)}")
    
    def _make_together_request(self, question: str) -> str:
        """Make request to Together AI API"""
        config = Config.get_api_config(APIProvider.TOGETHER)
        headers = Config.get_api_headers(APIProvider.TOGETHER)
        
        payload = {
            "model": config['model'],
            "messages": [
                {"role": "system", "content": Config.SYSTEM_PROMPT},
                {"role": "user", "content": f"Generate C code for: {question}"}
            ],
            "max_tokens": config['max_tokens'],
            "temperature": config['temperature']
        }
        
        response = requests.post(config['url'], headers=headers, json=payload)
        response.raise_for_status()
        
        data = response.json()
        return data['choices'][0]['message']['content'].strip()
    
    def _make_gemini_request(self, question: str) -> str:
        """Make request to Google Gemini API"""
        config = Config.get_api_config(APIProvider.GEMINI)
        api_key = Config.get_api_key(APIProvider.GEMINI)
        
        url = f"{config['url']}?key={api_key}"
        
        prompt = f"{Config.SYSTEM_PROMPT}\n\nGenerate C code for: {question}"
        
        payload = {
            "contents": [{
                "parts": [{
                    "text": prompt
                }]
            }],
            "generationConfig": {
                "temperature": config['temperature'],
                "maxOutputTokens": config['max_tokens']
            }
        }
        
        headers = Config.get_api_headers(APIProvider.GEMINI)
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        
        data = response.json()
        return data['candidates'][0]['content']['parts'][0]['text'].strip()
    
    def _make_openrouter_request(self, question: str) -> str:
        """Make request to OpenRouter API"""
        config = Config.get_api_config(APIProvider.OPENROUTER)
        headers = Config.get_api_headers(APIProvider.OPENROUTER)
        
        payload = {
            "model": config['model'],
            "messages": [
                {"role": "system", "content": Config.SYSTEM_PROMPT},
                {"role": "user", "content": f"Generate C code for: {question}"}
            ],
            "max_tokens": config['max_tokens'],
            "temperature": config['temperature']
        }
        
        response = requests.post(config['url'], headers=headers, json=payload)
        response.raise_for_status()
        
        data = response.json()
        return data['choices'][0]['message']['content'].strip()
    
    def _make_openai_request(self, question: str) -> str:
        """Make request to OpenAI API"""
        config = Config.get_api_config(APIProvider.OPENAI)
        headers = Config.get_api_headers(APIProvider.OPENAI)
        
        payload = {
            "model": config['model'],
            "messages": [
                {"role": "system", "content": Config.SYSTEM_PROMPT},
                {"role": "user", "content": f"Generate C code for: {question}"}
            ],
            "max_tokens": config['max_tokens'],
            "temperature": config['temperature']
        }
        
        response = requests.post(config['url'], headers=headers, json=payload)
        response.raise_for_status()
        
        data = response.json()
        return data['choices'][0]['message']['content'].strip()
    
    def _make_api_request(self, provider: APIProvider, question: str) -> str:
        """Make API request to specific provider"""
        request_methods = {
            APIProvider.TOGETHER: self._make_together_request,
            APIProvider.GEMINI: self._make_gemini_request,
            APIProvider.OPENROUTER: self._make_openrouter_request,
            APIProvider.OPENAI: self._make_openai_request
        }
        
        method = request_methods.get(provider)
        if not method:
            raise ValueError(f"Unsupported provider: {provider}")
        
        return method(question)
    
    def generate_c_code(self, question: str) -> str:
        """Generate C code with fallback support across multiple APIs"""
        last_error = None
        
        for provider in self.available_providers:
            try:
                print(f"Trying {provider.value} API...")
                generated_code = self._make_api_request(provider, question)
                print(f"[SUCCESS] Generated code using {provider.value}")
                return self._clean_code_output(generated_code)
                
            except requests.exceptions.RequestException as e:
                last_error = f"{provider.value} API request failed: {str(e)}"
                print(f"[FAILED] {provider.value} failed: {str(e)}")
                continue
            except KeyError as e:
                last_error = f"{provider.value} unexpected response format: {str(e)}"
                print(f"[FAILED] {provider.value} failed: Unexpected response format")
                continue
            except Exception as e:
                last_error = f"{provider.value} error: {str(e)}"
                print(f"[FAILED] {provider.value} failed: {str(e)}")
                continue
        
        # If all providers failed
        raise Exception(f"All API providers failed. Last error: {last_error}")
    
    def _clean_code_output(self, code: str) -> str:
        """Clean and format the generated code output"""
        # Remove markdown code blocks if present
        if code.startswith('```c'):
            code = code[4:]
        elif code.startswith('```'):
            code = code[3:]
        
        if code.endswith('```'):
            code = code[:-3]
        
        return code.strip()
    
    def save_code_to_file(self, code: str, filename: str = None) -> str:
        """Save the generated code to a C file with compilation instructions"""
        if filename is None:
            filename = Config.DEFAULT_OUTPUT_FILE
            
        try:
            # Add compilation instructions as comments at the bottom
            program_name = filename.replace('.c', '')
            compilation_comment = f"""

/*
 * VS Code Windows Terminal Commands:
 *
 * To compile and run this C program in VS Code terminal:
 *   gcc {filename} -o {program_name} && ./{program_name}
 *
 * Or run step by step:
 *   gcc {filename} -o {program_name}
 *   ./{program_name}
 */"""
            
            # Combine code with compilation instructions
            complete_code = code + compilation_comment
            
            with open(filename, 'w') as f:
                f.write(complete_code)
            return filename
        except Exception as e:
            raise Exception(f"Failed to save code to file: {str(e)}")
    
    def get_provider_status(self) -> Dict[str, Any]:
        """Get status of all configured providers"""
        status = {}
        for provider in APIProvider:
            api_key = Config.get_api_key(provider)
            config = Config.get_api_config(provider)
            
            status[provider.value] = {
                'configured': api_key is not None,
                'available': provider in self.available_providers,
                'daily_limit': config.get('daily_limit', 'Unknown'),
                'model': config.get('model', 'Unknown')
            }
        
        return status

def main():
    """Main function to run the C code generator"""
    print("=== Multi-API C Code Generator ===")
    print("This tool generates C code using multiple AI APIs with automatic fallback.")
    print()
    
    try:
        # Initialize the generator
        generator = CCodeGenerator()
        
        # Show provider status
        print("\nAPI Provider Status:")
        print("-" * 40)
        status = generator.get_provider_status()
        for provider, info in status.items():
            status_icon = "[OK]" if info['available'] else "[--]"
            limit_info = f" ({info['daily_limit']} req/day)" if info['daily_limit'] else ""
            print(f"{status_icon} {provider.upper()}: {info['model']}{limit_info}")
        
        print("\n" + "="*50)
        
        while True:
            # Get user input
            print("\nEnter your question/requirement for C code generation:")
            print("(Type 'quit', 'exit', or 'q' to stop)")
            question = input("> ").strip()
            
            if question.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if not question:
                print("Please enter a valid question.")
                continue
            
            print(f"\nGenerating C code for: {question}")
            print("-" * 50)
            
            try:
                # Generate code
                generated_code = generator.generate_c_code(question)
                
                # Display the generated code
                print("\n" + "="*60)
                print("GENERATED C CODE:")
                print("="*60)
                print(generated_code)
                print("="*60)
                
                # Ask if user wants to save to file
                save_choice = input("\nSave to file? (y/n): ").strip().lower()
                if save_choice in ['y', 'yes']:
                    while True:
                        filename = input("Enter filename for the C code: ").strip()
                        if filename:
                            # Add .c extension if not present
                            if not filename.endswith('.c'):
                                filename += '.c'
                            
                            try:
                                saved_file = generator.save_code_to_file(generated_code, filename)
                                print(f"Code saved to: {saved_file}")
                                break
                            except Exception as e:
                                print(f"Error saving file: {e}")
                                print("Please try a different filename.")
                        else:
                            print("Please enter a valid filename.")
                
            except Exception as e:
                print(f"Error: {str(e)}")
                print("Please try again with a different question.")
    
    except Exception as e:
        print(f"Initialization error: {str(e)}")
        print("Please check your API keys and try again.")
        sys.exit(1)

if __name__ == "__main__":
    main()