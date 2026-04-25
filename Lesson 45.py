#Calculate the time complexity of the recursive function.
def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

n_term = 5
print(f"The {n_term}th Fibonacci number is: {fibonacci_recursive(n_term)}")
#Do the basic asymptomatic analysis for the functions written in the previous activity.
def print_items_linear(n):
    for i in range(n):
        print(f"Item: {i}")
def print_items_quadratic(n):
    for i in range(n):
        for j in range(n):
            print(f"Coordinates: {i}, {j}")
test_val = 3
print("--- Linear Execution ---")
print_items_linear(test_val)

print("\n--- Quadratic Execution ---")
print_items_quadratic(test_val)