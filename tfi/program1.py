# running python scripts
print("hi")

print("hii")

a = 10
b = 20
sum = a + b
print("Sum=", sum)
#Subtract Two number
a = 10
b = 5
sum = a + b
print("Differnece=", a - b)
#4 Multiply Two numbers
a = 6
b = 7
print("product =", a * b)
#5. Divide two numbers
a = 20
b = 4
print("Quotient=", a / b)
#6. Find Even or Odd
num = 8
if num % 2 == 0:
    print("Even")
else:
    print("Odd")
#7. Find the largest of two numbers
a = 15
b = 25
if a > b:
    print(a, "is greater")
else:
    print(b, "is greater")
#Swap Two numbers
a = 5
b = 10
a, b = b, a
print("a =",a)
print("b =", b)
#print Number from 1 to 10
for i in range(1, 11):
    print(i)
#find the Factorial of a number
num = 5
fact = 1
for i in range(1, num + 1):
    fact = fact * i
print("Factorial=", fact)
#11CHECK POSITIVE, negative, zero
num= -5
if num > 0:
    print("positive")
elif num <0:
    print("Negative")
else:
    print("Zero")
#Reverse a String
text= "Python"
print(text[::-1])





