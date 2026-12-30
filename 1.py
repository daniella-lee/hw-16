print ("===================")
print ("function calculator")
print ("===================")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

print("function calculator")

try:
    num1 = float(input("enter the first number: "))
    num2 = float(input("enter the second number: "))
    operation = input("choose an operation (add, subtract, multiply, divide): ").strip().lower()

    if operation == "add":
        print("result:", add(num1, num2))
    elif operation == "subtract":
        print("result:", subtract(num1, num2))
    elif operation == "multiply":
        print("result:", multiply(num1, num2))
    elif operation == "divide":
        print("result:", divide(num1, num2))
    else:
        print("unknown operation.")

except ValueError:
    print("invalid input. please enter numbers only.")
except ZeroDivisionError:
    print("error: you cannot divide by zero.")
finally:
    print("thank you for using the function calculator!")
