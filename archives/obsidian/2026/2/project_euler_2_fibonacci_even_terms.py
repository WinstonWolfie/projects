a, b = 2, 8
fib_sum = 0

while a <= 4000000:
    fib_sum += a
    a, b = b, 4 * b + a

print(fib_sum)
