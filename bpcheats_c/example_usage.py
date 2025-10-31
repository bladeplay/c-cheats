#!/usr/bin/env python3
"""
Example usage of C Code Generator
This script demonstrates how to use the CCodeGenerator class programmatically
"""

import os
from c_code_generator import CCodeGenerator

def example_usage():
    """Example of using the C Code Generator programmatically"""
    
    # Check if API key is set
    if not os.getenv('OPENAI_API_KEY'):
        print("Warning: OPENAI_API_KEY environment variable not set.")
        print("This example will not work without a valid API key.")
        print("\nTo set your API key:")
        print("Windows: set OPENAI_API_KEY=your_key_here")
        print("Linux/Mac: export OPENAI_API_KEY=your_key_here")
        return
    
    try:
        # Initialize the generator
        generator = CCodeGenerator()
        
        # Example questions to generate C code
        examples = [
            "Create a simple calculator program with basic operations",
            "Write a function to find the maximum element in an array",
            "Implement a program to check if a number is prime",
            "Create a structure for a student with name, age, and grade"
        ]
        
        print("=== C Code Generator Examples ===\n")
        
        for i, question in enumerate(examples, 1):
            print(f"Example {i}: {question}")
            print("-" * 50)
            
            try:
                # Generate code
                generated_code = generator.generate_c_code(question)
                print(generated_code)
                
                # Save to file with descriptive name
                question_words = question.lower().replace(" ", "_").replace(",", "")
                filename = f"example_{i}_{question_words[:20]}.c"
                generator.save_code_to_file(generated_code, filename)
                print(f"\nCode saved to: {filename}")
                
            except Exception as e:
                print(f"Error generating code: {e}")
            
            print("\n" + "="*60 + "\n")
    
    except Exception as e:
        print(f"Initialization error: {e}")

if __name__ == "__main__":
    example_usage()