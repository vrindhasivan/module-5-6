#2. Input Name
name = input("Enter your name:")
print("Hello",name)
#3. Add Two Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum=", a + b)
#Find Largest Number
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print(a, "is greater")
else:
    print(b, "is greater")
#Even or odd
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")
#Multiplication Table
n = int(input("Enter a number:"))
for i in range(1,11):
    print(n, "x", i, "=", n*i)
    #Factorial
n = int(input("Enter a number: "))
fact = 1
for i in range(1,n+1):
    fact = fact * i
print("Factorial =", fact)
#prime Number
n = int(input("Enter a number:"))
for i in range(2,n):
    if n % i == 0:
        print("Not Prime")
        break
    else:
        print("Prime")
    #fibonacci series
    a = 0
    b = 1
    for i in range(10):
        print(a)
        a,b = b,a+b
#10. Reverse String
text = input("Enter a string: ")
print(text[::-1])
#11. Count Vowels
text = input("Enter a string: ")
count = 0
for ch in text.lower():
    if ch in "aeiou":
        count += 1
print("Vowels =",count)
#12. List example
numbers = [10,20,30,40,50]
print(numbers)
print("First element =", numbers[0])
#13. Tuple example
t = (1,2,3,4)
print(t)
#14. Set Example
s = {1,2,3,4,4,5}
print(s)
#Dictionary Example
student = {
    "Name":"Anu",
    "Age":20,
    "Course":"python"

}
print(student)

#Function Example
def add(a,b):
    return a+b
print(add(10,20))
#17 Lambda Function
square = lambda x: x*x
print(square(5))
#18. except handling
try:
    a = int(input("Enter number: "))
    b = int(input("Enter number: "))
    print(a/b)
except ZeroDivisionError:
    print("Cannot divide by zero")
    #class and object
class Student:
     def display(self):
    
        print("Welcome to Python")

s = Student()
s.display()
#InHERITANCE
class Animal:
    def sound(self):
        print("Animal makes sound")
class Dog(Animal):
    def bark(self):
        print("Dog barks")
d = Dog()
d.sound()
d.bark()