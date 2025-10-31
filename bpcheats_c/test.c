#include <stdio.h> // Include standard input/output header for printf function

// Function prototype declaration
int addTwo(int value);

int main() {
    int number;
    int result;

    // Prompt the user for input
    printf("Enter a number to add 2 to it: ");
    scanf("%d", &number); // Read an integer from the user

    // Call the function 'addTwo' with the user's input
    result = addTwo(number);

    // Print the result after adding 2
    printf("Result after adding 2: %d\n", result);

    return 0; // Return 0 to indicate successful execution of the program
}

// Function definition to add 2 to the input value
int addTwo(int value) {
    return value + 2; // Add 2 to the input value and return the result
}