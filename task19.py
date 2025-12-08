def fib(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return 1
    else:
        memo[n] = fib(n-1, memo) + fib(n-2, memo)
        return memo[n]
n = int(input("Enter the value of n: "))
print(f"The {n}th Fibonacci number is: {fib(n)}.")