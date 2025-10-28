def add(a,b):
    """Add two number"""
    return a+b


def sub(a,b):
    """Substract b from a"""
    return a-b


def mul(a,b):
    """Multiply two numbers"""
    return a*b

def div(a,b):
    """Divided a by b , handel the divide error"""
    if b ==0:
        return "Error, b part is not possibale for 0."
    return a/b