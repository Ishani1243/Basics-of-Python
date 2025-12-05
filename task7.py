def fibonacci(n):
    if n < 2:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)
x = int(input("enter a number"))
for i in range(x):
    print(fibonacci(i))