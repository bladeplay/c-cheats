#!/usr/bin/env python3
"""
Demo script showing how the C Code Generator works
"""

from c_code_generator import CCodeGenerator

def demo():
    print("=== C Code Generator Demo ===\n")
    
    # Initialize the generator
    print("1. Initializing the generator...")
    generator = CCodeGenerator()
    
    # Show provider status
    print("\n2. Checking API provider status...")
    status = generator.get_provider_status()
    for provider, info in status.items():
        status_icon = "[OK]" if info['available'] else "[--]"
        limit_info = f" ({info['daily_limit']} req/day)" if info['daily_limit'] else ""
        print(f"   {status_icon} {provider.upper()}: {info['model']}{limit_info}")
    
    # Example questions to demonstrate
    questions = [
        "Create a simple hello world program in C",
        "Write a function to calculate factorial of a number",
        "Create a program to find the maximum of two numbers"
    ]
    
    print(f"\n3. Demo Questions (would generate C code for these):")
    for i, question in enumerate(questions, 1):
        print(f"   {i}. {question}")
    
    print(f"\n4. How to use:")
    print("   - Run: python c_code_generator.py")
    print("   - Enter any of the above questions")
    print("   - Get generated C code")
    print("   - Save to .c file if needed")
    
    print(f"\n5. The application is ready to use with pre-configured API keys!")
    print("   No additional setup required.")

if __name__ == "__main__":
    demo()