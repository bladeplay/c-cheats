#include <stdio.h>
#include <stdlib.h>

int main() {
  // Declare variables to store the two numbers and the result of operations.
  float num1, num2, sum, difference, product, quotient;

  // Prompt the user to enter two numbers.
  printf("Enter two numbers: ");
  //Error handling: Check for successful input.
  if (scanf("%f %f", &num1, &num2) != 2) {
    printf("Invalid input. Please enter two numbers.\n");
    return 1; // Indicate an error
  }


  // Perform mathematical operations.
  sum = num1 + num2;
  difference = num1 - num2;
  product = num1 * num2;

  //Handle division by zero.
  if (num2 == 0) {
    printf("Error: Cannot divide by zero.\n");
  } else {
    quotient = num1 / num2;
  }

  // Print the results.
  printf("Sum: %.2f\n", sum);
  printf("Difference: %.2f\n", difference);
  printf("Product: %.2f\n", product);
  if (num2 !=0) {
    printf("Quotient: %.2f\n", quotient);
  }

  return 0; // Indicate successful execution.
}

/*
 * VS Code Windows Terminal Commands:
 *
 * To compile and run this C program in VS Code terminal:
 *   gcc cal.c -o cal && ./cal
 *
 * Or run step by step:
 *   gcc cal.c -o cal
 *   ./cal
 */