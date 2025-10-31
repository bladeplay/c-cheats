"""
Configuration settings for C Code Generator with multiple API providers
"""

import os
from typing import Optional, Dict, Any
from enum import Enum

class APIProvider(Enum):
    """Supported API providers"""
    TOGETHER = "together"
    GEMINI = "gemini"
    OPENROUTER = "openrouter"
    OPENAI = "openai"

class Config:
    """Configuration class for API settings and application parameters"""
    
    # API Keys Configuration
    TOGETHER_API_KEY: Optional[str] = os.getenv('TOGETHER_API_KEY', 'apikey-9b5ac8776a744e3ca508fad0bc26e72d')
    GEMINI_API_KEY: Optional[str] = os.getenv('GEMINI_API_KEY', 'AIzaSyAxjQlTYK62vmh3GaNLrlhYKrblTv1KtV4')
    OPENROUTER_API_KEY: Optional[str] = os.getenv('OPENROUTER_API_KEY', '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')
    OPENAI_API_KEY: Optional[str] = os.getenv('OPENAI_API_KEY')
    
    # API URLs and Endpoints
    API_CONFIGS = {
        APIProvider.TOGETHER: {
            'url': 'https://api.together.xyz/v1/chat/completions',
            'model': 'meta-llama/Llama-2-7b-chat-hf',
            'max_tokens': 1500,
            'temperature': 0.3,
            'daily_limit': 1000,
            'enabled': False  # Invalid API key
        },
        APIProvider.GEMINI: {
            'url': 'https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent',
            'model': 'gemini-1.5-flash',
            'max_tokens': 1500,
            'temperature': 0.3,
            'daily_limit': 200,
            'enabled': True
        },
        APIProvider.OPENROUTER: {
            'url': 'https://openrouter.ai/api/v1/chat/completions',
            'model': 'microsoft/wizardlm-2-8x22b',
            'max_tokens': 1500,
            'temperature': 0.3,
            'daily_limit': 200,
            'enabled': True  # Working API
        },
        APIProvider.OPENAI: {
            'url': 'https://api.openai.com/v1/chat/completions',
            'model': 'gpt-3.5-turbo',
            'max_tokens': 1500,
            'temperature': 0.3,
            'daily_limit': None,  # Depends on plan
            'enabled': False  # Not configured
        }
    }
    
    # Priority order for API fallback (highest priority first)
    API_PRIORITY = [
        APIProvider.OPENROUTER,  # Primary - Working API with 200 free requests/day
        APIProvider.GEMINI,      # Secondary - 200 free requests/day (fixed endpoint)
        APIProvider.TOGETHER,    # Disabled - Invalid API key
        APIProvider.OPENAI       # Fallback - requires paid plan
    ]
    
    # Output Configuration
    DEFAULT_OUTPUT_FILE: str = "generated_code.c"
    
    # System Prompt for C Code Generation
    SYSTEM_PROMPT: str = """You are a C programming expert. Generate clean, well-commented C code based on the user's request. 
    Follow these guidelines:
    1. Include necessary headers
    2. Write proper main function if needed
    3. Add comments explaining the code
    4. Use proper C syntax and best practices
    5. Handle edge cases and errors where appropriate
    6. Only return the C code, no additional explanations unless specifically requested"""
    
    @classmethod
    def get_available_providers(cls) -> list:
        """Get list of available API providers based on configured keys and enabled status"""
        available = []
        
        # Check both API key presence and enabled status
        if cls.TOGETHER_API_KEY and cls.API_CONFIGS[APIProvider.TOGETHER].get('enabled', True):
            available.append(APIProvider.TOGETHER)
        if cls.GEMINI_API_KEY and cls.API_CONFIGS[APIProvider.GEMINI].get('enabled', True):
            available.append(APIProvider.GEMINI)
        if cls.OPENROUTER_API_KEY and cls.API_CONFIGS[APIProvider.OPENROUTER].get('enabled', True):
            available.append(APIProvider.OPENROUTER)
        if cls.OPENAI_API_KEY and cls.API_CONFIGS[APIProvider.OPENAI].get('enabled', True):
            available.append(APIProvider.OPENAI)
            
        # Sort by priority
        return [provider for provider in cls.API_PRIORITY if provider in available]
    
    @classmethod
    def get_api_key(cls, provider: APIProvider) -> Optional[str]:
        """Get API key for specific provider"""
        key_mapping = {
            APIProvider.TOGETHER: cls.TOGETHER_API_KEY,
            APIProvider.GEMINI: cls.GEMINI_API_KEY,
            APIProvider.OPENROUTER: cls.OPENROUTER_API_KEY,
            APIProvider.OPENAI: cls.OPENAI_API_KEY
        }
        return key_mapping.get(provider)
    
    @classmethod
    def get_api_headers(cls, provider: APIProvider) -> Dict[str, str]:
        """Get API headers for specific provider"""
        api_key = cls.get_api_key(provider)
        
        if provider == APIProvider.GEMINI:
            return {
                "Content-Type": "application/json"
            }
        else:
            return {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
    
    @classmethod
    def get_api_config(cls, provider: APIProvider) -> Dict[str, Any]:
        """Get complete API configuration for provider"""
        return cls.API_CONFIGS.get(provider, {})
    
    @classmethod
    def validate_config(cls) -> bool:
        """Validate that at least one API provider is configured"""
        return len(cls.get_available_providers()) > 0