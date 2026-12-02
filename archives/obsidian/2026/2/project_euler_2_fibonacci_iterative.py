a, b = 1, 2
fib_sum = 0

while a <= 4000000:
    if a % 2 == 0:
        fib_sum += a
    a, b = b, a + b  # Pythonic way to swap and update variables

print(fib_sum)
