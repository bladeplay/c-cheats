Certainly! Below is the C code that prompts the user to enter the size of an array and then the values for that array. It then prints out all the values in the array.

```c
#include <stdio.h>
#include <stdlib.h> // For dynamic memory allocation

int main() {
    int size, i;
    
    // Prompt user for the size of the array
    printf("Enter the size of the array: ");
    scanf("%d", &size);
    
    // Allocate memory for the array dynamically
    int *array = (int *)malloc(size * sizeof(int));
    if (array == NULL) {
        // Check if memory allocation was successful
        fprintf(stderr, "Failed to allocate memory for the array.\n");
        return EXIT_FAILURE;
    }
    
    // Prompt user to enter the array elements
    printf("Enter %d elements of the array:\n", size);
    for (i = 0; i < size; i++) {
        printf("Element %d: ", i + 1);
        scanf("%d", &array[i]);
    }
    
    // Print all the values in the array
    printf("Array elements are:\n");
    for (i = 0; i < size; i++) {
        printf("%d ", array[i]);
    }
    printf("\n");
    
    // Free the allocated memory
    free(array);
    
    return EXIT_SUCCESS;
}
```

This code uses dynamic memory allocation to create an array of the size specified by the user. It's important to check if `malloc` returns `NULL`, which would indicate that memory allocation failed. After using the array, the allocated memory is freed using `free` to prevent memory leaks.

/*
 * VS Code Windows Terminal Commands:
 *
 * To compile and run this C program in VS Code terminal:
 *   gcc array.c -o array && ./array
 *
 * Or run step by step:
 *   gcc array.c -o array
 *   ./array
 */