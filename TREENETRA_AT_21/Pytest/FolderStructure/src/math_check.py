import math


def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def divide(a,b):
    if b==0:
        raise ZeroDivisionError("division by zero")
    return a/b

def factorial(n):
    if n<0:
        raise ValueError("cannot calculate factorial of negative number")
    return math.factorial(n)

#
# import sys
# print(sys.platform.startswith('win'))