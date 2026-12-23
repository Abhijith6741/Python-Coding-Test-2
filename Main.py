def add(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a * b 
def divide(a,b):
    return a / b

try:
    a = int(input("Enter the first number:"))
    b = int(input("Enter the second number:"))
    print("The Sum of the two numbersis",add(a,b))
    print("The Subtraction of the two numbers is",subtract(a,b))
    print("The multiplication of the two numbers is",multiply(a,b))
    print("THe divison of the two numbers is",divide(a,b))
except ValueError:
    print("Enter a Valid Integer!")
except ZeroDivisionError:
    print("Divison by Zero is an error!")