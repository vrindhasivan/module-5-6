try:
    a = int(input("enter first num: "))
    b = int(input("enter second num: "))
    result = a/b
    print("Result =", result)
except ZeroDivisionError:#if second number error
    print("Cannot divide by zero")