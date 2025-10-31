#include <stdio.h>

int main() {
  int i = 1; // Initialize counter
  int sum = 0; // Initialize sum
  
  // Loop through the first 5 natural numbers
  while (i <= 5) {
    sum += i; // Add the current number to the sum
    i++;     // Increment the counter
  }

  printf("Sum of the first 5 natural numbers: %d\n", sum); //Print the sum

  return 0; // Indicate successful execution
}

/*
 * VS Code Windows Terminal Commands:
 *
 * To compile and run this C program in VS Code terminal:
 *   gcc python c_code_generator.py.c -o python c_code_generator.py && ./python c_code_generator.py
 *
 * Or run step by step:
 *   gcc python c_code_generator.py.c -o python c_code_generator.py
 *   ./python c_code_generator.py
 */