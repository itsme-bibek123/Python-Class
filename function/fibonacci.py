# Fibonacci using a Function (Iterative Method)
# A sequence where each number is the sum of the two preceding ones.
# Usually starts with 0 and 1.
# Example:

# 0, 1, 1, 2, 3, 5, 8, 13, 21, ...
# using iteration 
def fibonacci(n):
    a,b=0,1
    for i in range(n):
        print(a,end='')
        a, b=b, a+b
fibonacci(10)  

# using recursion 
def fibonnaic_recursive(n):
    if n<=0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonnaic_recursive(n-1)+fibonnaic_recursive(n-2)