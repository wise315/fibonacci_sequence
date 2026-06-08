def print_fibonacci(n):
    """Generates and prints the first n numbers of the Fibonacci sequence."""
    
    # Handle edge cases where the user asks for 0 or negative numbers
    if n <= 0:
        print("Please enter a positive integer.")
        return
    
    # If they only want the first number, just print 0
    if n == 1:
        print("Fibonacci Sequence: [0]")
        return

    # Start the sequence with the first two mandatory numbers
    fib_sequence = [0, 1]
    
    # Loop to calculate the rest of the numbers up to n
    for _ in range(2, n):
        # The next number is the sum of the last two numbers in the list
        next_number = fib_sequence[-1] + fib_sequence[-2]
        fib_sequence.append(next_number)
        
    print(f"Fibonacci Sequence ({n} numbers): {fib_sequence}")

# Ask the user how many numbers they want to see
user_input = int(input("How many Fibonacci numbers do you want to print? "))
print_fibonacci(user_input)