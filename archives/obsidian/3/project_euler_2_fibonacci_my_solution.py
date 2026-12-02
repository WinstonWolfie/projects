# By considering the terms in the Fibonacci sequence whose values do not exceed four million, find the sum of the even-valued terms.

# Initialize the dictionary with base cases
fib_cache = {0: 0, 1: 1}

def fibonacci(n):
    # Check if the value has already been computed
    if n in fib_cache:
        return fib_cache[n]

    # Compute, store in the dictionary, and return the result
    fib_cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
    return fib_cache[n]

def is_even(num):
    return num % 2 == 0

fib = 0
fib_sum = 0
n = 1
while fib < 4000000:
    fib = fibonacci(n)
    if is_even(fib):
        fib_sum += fib
    n += 1

print(fib_sum)
