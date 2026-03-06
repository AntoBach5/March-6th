def factorial(x):
    """This is a recursive function to find the factorial of an integer"""
    if x == 0 or x == 1:
        return 1
    else:
        return x * factorial(x-1)

print(factorial.__doc__)
print("The factorial of ZERO is: ",factorial(0))
print("The factorial of ONE is: ",factorial(1))
print("The factorial of TWO is: ",factorial(2))
print("The factorial of THREE is: ",factorial(3))
print("The factorial of FOUR is: ",factorial(4))
print("The factorial of FIVE is: ",factorial(5))