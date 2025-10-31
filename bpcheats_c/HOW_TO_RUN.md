# How to Run the C Code Generator

## Quick Start (3 Simple Steps)

### Step 1: Install Python Dependencies
Open your terminal/command prompt in this folder and run:
```bash
pip install requests
```

### Step 2: Run the Application
```bash
python c_code_generator.py
```

### Step 3: Start Generating Code!
- Enter your question when prompted
- Get C code generated automatically
- Save to file if needed

## Example Usage

When you run the program, you'll see:
```
=== Multi-API C Code Generator ===
This tool generates C code using multiple AI APIs with automatic fallback.

Initialized with 3 available API provider(s)
Primary provider: together
Fallback providers: openrouter, gemini

API Provider Status:
----------------------------------------
[OK] TOGETHER: meta-llama/Llama-2-7b-chat-hf (1000 req/day)
[OK] OPENROUTER: microsoft/wizardlm-2-8x22b (200 req/day)
[OK] GEMINI: gemini-pro (200 req/day)
[--] OPENAI: gpt-3.5-turbo

==================================================

Enter your question/requirement for C code generation:
(Type 'quit', 'exit', or 'q' to stop)
> 
```

Then just type your question, for example:
```
> Create a function to add two numbers

Trying openrouter API...
[SUCCESS] Generated code using openrouter

============================================================
GENERATED C CODE:
============================================================
#include <stdio.h>

int add(int a, int b) {
    return a + b;
}

int main() {
    int num1, num2;
    printf("Enter two numbers: ");
    scanf("%d %d", &num1, &num2);
    printf("Sum: %d\n", add(num1, num2));
    return 0;
}
============================================================

Save to file? (y/n): y
Enter filename for the C code: calculator
Code saved to: calculator.c
```

**Note**: The application now requires you to enter a filename when saving. It automatically adds the `.c` extension if you don't include it.

### **VS Code Terminal Commands Included**

Every saved C file automatically includes VS Code Windows terminal commands at the bottom:

```c
/*
 * VS Code Windows Terminal Commands:
 *
 * To compile and run this C program in VS Code terminal:
 *   gcc calculator.c -o calculator && ./calculator
 *
 * Or run step by step:
 *   gcc calculator.c -o calculator
 *   ./calculator
 */
```

Just copy and paste these commands directly into your VS Code terminal to compile and run your C programs!

## Troubleshooting

### If you get "pip is not recognized":
1. Make sure Python is installed
2. Try: `python -m pip install requests`

### If you get "python is not recognized":
1. Make sure Python is installed and added to PATH
2. Try: `py c_code_generator.py` (on Windows)

### If you get import errors:
Make sure you're in the correct folder with all the files.

## That's it!
The application comes with pre-configured API keys, so it should work immediately without any additional setup.