# Multi-API C Code Generator

A Python-based tool that takes natural language questions as input and generates C code using multiple AI APIs with automatic fallback support.

## Features

- **Multiple API Support**: Together AI, Google Gemini, OpenRouter, and OpenAI
- **Automatic Fallback**: If one API fails, automatically tries the next available
- **Interactive CLI**: User-friendly command-line interface
- **Natural Language Processing**: Convert plain English to C code
- **Code Formatting**: Clean output with proper C syntax
- **File Saving**: Save generated code to `.c` files
- **Provider Status**: Real-time status of all configured APIs
- **Error Handling**: Comprehensive error handling and validation

## Supported API Providers

| Provider | Daily Limit | Cost | Priority |
|----------|-------------|------|----------|
| **Together AI** | 1,000 requests | Free | Primary |
| **OpenRouter** | 200 requests | Free | Secondary |
| **Google Gemini** | 200 requests | Free | Tertiary |
| **OpenAI** | Usage-based | Paid | Fallback |

## Prerequisites

- Python 3.6 or higher
- At least one API key from supported providers
- Internet connection

## Quick Setup

The application comes pre-configured with working API keys for immediate use:

1. **Clone/Download** this repository
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application**:
   ```bash
   python c_code_generator.py
   ```

That's it! The application will automatically use the pre-configured API keys.

## API Configuration

### Pre-configured Keys (Ready to Use)

The application includes working API keys in [`config.py`](config.py:23):
- **Together AI**: `apikey-9b5ac8776a744e3ca508fad0bc26e72d`
- **Google Gemini**: `AIzaSyAxjQlTYK62vmh3GaNLrlhYKrblTv1KtV4`
- **OpenRouter**: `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`

### Using Your Own Keys (Optional)

If you want to use your own API keys, you can:

1. **Set environment variables**:
   ```bash
   # Windows
   set TOGETHER_API_KEY=your_key_here
   set GEMINI_API_KEY=your_key_here
   set OPENROUTER_API_KEY=your_key_here
   
   # Linux/Mac
   export TOGETHER_API_KEY=your_key_here
   export GEMINI_API_KEY=your_key_here
   export OPENROUTER_API_KEY=your_key_here
   ```

2. **Or copy and modify the template**:
   ```bash
   cp .env.template .env
   # Edit .env with your keys
   ```

### Getting Your Own API Keys

- **Together AI**: [https://together.ai/](https://together.ai/) - 1,000 free requests/day
- **Google Gemini**: [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey) - 200 free requests/day
- **OpenRouter**: [https://openrouter.ai/](https://openrouter.ai/) - 200 free requests/day
- **OpenAI**: [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys) - Paid service

## Usage

### Basic Usage

Run the main script:
```bash
python c_code_generator.py
```

### Example Session

```
=== Multi-API C Code Generator ===
This tool generates C code using multiple AI APIs with automatic fallback.

Initialized with 3 available API provider(s)
Primary provider: together
Fallback providers: openrouter, gemini

API Provider Status:
----------------------------------------
✓ TOGETHER: meta-llama/Llama-2-7b-chat-hf (1000 req/day)
✓ OPENROUTER: microsoft/wizardlm-2-8x22b (200 req/day)
✓ GEMINI: gemini-pro (200 req/day)
✗ OPENAI: gpt-3.5-turbo

==================================================

Enter your question/requirement for C code generation:
(Type 'quit', 'exit', or 'q' to stop)
> Create a function to calculate factorial of a number

Generating C code for: Create a function to calculate factorial of a number
--------------------------------------------------
Trying together API...
✓ Successfully generated code using together

============================================================
GENERATED C CODE:
============================================================
#include <stdio.h>

// Function to calculate factorial of a number
long long factorial(int n) {
    if (n < 0) {
        printf("Error: Factorial is not defined for negative numbers.\n");
        return -1;
    }
    if (n == 0 || n == 1) {
        return 1;
    }
    
    long long result = 1;
    for (int i = 2; i <= n; i++) {
        result *= i;
    }
    return result;
}

int main() {
    int number;
    printf("Enter a number to calculate its factorial: ");
    scanf("%d", &number);
    
    long long result = factorial(number);
    if (result != -1) {
        printf("Factorial of %d is %lld\n", number, result);
    }
    
    return 0;
}
============================================================

Save to file? (y/n): y
Enter filename (default: generated_code.c): factorial.c
Code saved to: factorial.c
```

### Sample Questions You Can Ask

- "Create a function to sort an array using bubble sort"
- "Write a program to find the largest element in an array"
- "Implement a linked list with insert and delete operations"
- "Create a program to check if a string is a palindrome"
- "Write a function to calculate the GCD of two numbers"
- "Implement binary search algorithm"
- "Create a program to reverse a string"
- "Write a simple calculator with basic operations"
- "Implement a stack data structure"
- "Create a program to find prime numbers"

## File Structure

```
c_code_generator/
├── c_code_generator.py    # Main application with multi-API support
├── config.py             # API configuration and provider management
├── requirements.txt      # Python dependencies
├── .env.template         # Environment variables template
├── test_generator.py     # Test suite
├── example_usage.py      # Programmatic usage examples
└── README.md            # This documentation
```

## Advanced Features

### Programmatic Usage

```python
from c_code_generator import CCodeGenerator
from config import APIProvider

# Initialize with specific provider
generator = CCodeGenerator(preferred_provider=APIProvider.TOGETHER)

# Generate code
code = generator.generate_c_code("Create a hello world program")

# Save to file
generator.save_code_to_file(code, "hello.c")

# Check provider status
status = generator.get_provider_status()
print(status)
```

### API Fallback System

The application automatically tries APIs in this order:
1. **Together AI** (Primary - highest daily limit)
2. **OpenRouter** (Secondary fallback)
3. **Google Gemini** (Tertiary fallback)
4. **OpenAI** (Final fallback - if configured)

If one API fails, it immediately tries the next available provider.

## Testing

Run the test suite:
```bash
python test_generator.py
```

The tests verify:
- Code cleaning functionality
- File saving operations
- API integration (with mocked responses)

## Configuration Details

### API Models Used

- **Together AI**: `meta-llama/Llama-2-7b-chat-hf`
- **OpenRouter**: `microsoft/wizardlm-2-8x22b`
- **Google Gemini**: `gemini-pro`
- **OpenAI**: `gpt-3.5-turbo`

### Request Parameters

- **Max Tokens**: 1500
- **Temperature**: 0.3 (for consistent, deterministic output)
- **System Prompt**: Optimized for C code generation

## Troubleshooting

### Common Issues

1. **"No API keys configured" error**
   - The pre-configured keys should work immediately
   - If using your own keys, ensure they're properly set

2. **"All API providers failed" error**
   - Check your internet connection
   - Verify API keys are valid and have remaining quota
   - Try again later if rate limits are exceeded

3. **Poor code quality**
   - Try rephrasing your question more specifically
   - Break complex requirements into smaller parts
   - Provide more context in your question

### Rate Limits

- **Together AI**: 1,000 requests/day
- **OpenRouter**: 200 requests/day
- **Google Gemini**: 200 requests/day
- **OpenAI**: Depends on your plan

The application will automatically switch to fallback providers when limits are reached.

## Benefits of Multi-API Approach

1. **High Availability**: If one service is down, others continue working
2. **Rate Limit Management**: Automatically switches when limits are reached
3. **Cost Optimization**: Uses free tiers first, paid services as fallback
4. **Quality Comparison**: Different models may produce different code styles
5. **Reliability**: Reduces dependency on a single provider

## License

This project is provided as-is for educational and development purposes.

## Contributing

Feel free to submit issues, feature requests, or improvements to enhance the tool's functionality.

---

**Ready to use immediately with pre-configured API keys!**