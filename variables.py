name = "Rahul" #example of variable
age = 20
marks = 85.5

print(name)
print(age)
print(marks)

def student(): #local variable
    name = "Rahul"
    print(name)

student()

name = "Rahul" #global variable

def student():
    print(name)

student()
print(name)

a, b, c = 10, 20, 30 #Assigning different values to multiple variables in a single line

print(a)
print(b)
print(c)

a = b = c = 50 #Assigning the same value to multiple variables in a single line

print(a)
print(b)
print(c)

numbers = (10, 20, 30) #Assigning values using unpacking

a, b, c = numbers

print(a, b, c)

x = 10 # Changing the value of a variable
print(x)

x = 50
print(x)

a = 10 #Checking the type of a variable
b = 10.5
c = "Python"
d = True

print(type(a))
print(type(b))
print(type(c))
print(type(d))

x = 100 #deleting a variable
print(x)

del x

x = 10 #Dynamic typing in Python
print(type(x))

x = "Hello"
print(type(x))

x = 10.5
print(type(x))

a = 10 #Add two numbers using variables
b = 20

sum = a + b

print("Addition =", sum)

a = 10 #Swapping values of two variables
b = 20

a, b = b, a

print("a =", a)
print("b =", b)

name = "Sujit"#Storing student information using variables
roll_no = 101
marks = 85.5

print("Student Name:", name)
print("Roll Number:", roll_no)
print("Marks:", marks)

a = 50#subtracting two numbers using variables
b = 20
result = a - b

print("Subtraction =", result)

a = 5#multiplying two numbers using variables
b = 10
result = a * b

print("Multiplication =", result)

a = 20 #dividing two numbers using variables
b = 5
result = a / b

print("Division =", result)

a = 5 #calculating the square of a number using variables
square = a * a

print("Square =", square)

a = 3#calculating the cube of a number using variables
cube = a * a * a

print("Cube =", cube)

a = 10#calculating the average of three numbers using variables
b = 20
c = 30

average = (a + b + c) / 3

print("Average =", average)

length = 10#calculating the area of a rectangle using variables
breadth = 5

area = length * breadth

print("Area =", area)

side = 6#calculating the area of a square using variables

area = side * side

print("Area =", area)

pi = 3.14#calculating the area of a circle using variables
r = 5

area = pi * r * r

print("Area =", area)

p = 1000#calculating simple interest using variables
r = 5
t = 2

si = (p * r * t) / 100

print("Simple Interest =", si)

c = 37#converting Celsius to Fahrenheit using variables

f = (c * 9/5) + 32

print("Fahrenheit =", f)

english = 80#calculating total marks and percentage using variables
maths = 90
science = 85

total = english + maths + science
percentage = total / 3

print("Total Marks =", total)
print("Percentage =", percentage)

km = 5#converting kilometers to metres using variables

metres = km * 1000

print("Metres =", metres)

length = 10#calculating the perimeter of a rectangle using variables
breadth = 5

perimeter = 2 * (length + breadth)

print("Perimeter =", perimeter)

basic_salary = 15000#calculating gross salary using variables
hra = 2000
da = 1000

gross_salary = basic_salary + hra + da

print("Gross Salary =", gross_salary)

age1 = 25#calculating the difference between two ages using variables
age2 = 20

difference = age1 - age2

print("Age Difference =", difference)

a = int(input("Enter first number: "))#ADD TWO NUMBERS USING VARIABLES
b = int(input("Enter second number: "))

sum = a + b

print("Sum =", sum)

name = input("Enter student name: ")#STORING STUDENT INFORMATION USING VARIABLES

m1 = int(input("Enter marks 1: "))
m2 = int(input("Enter marks 2: "))
m3 = int(input("Enter marks 3: "))

total = m1 + m2 + m3
percentage = total / 3

print("Name:", name)
print("Total:", total)
print("Percentage:", percentage)

price = float(input("Enter product price: "))#CALCULATING TOTAL BILL USING VARIABLES
quantity = int(input("Enter quantity: "))

total = price * quantity

print("Total Bill =", total)

a = int(input("Enter a: "))#SWAPPING TWO NUMBERS USING A TEMPORARY VARIABLE
b = int(input("Enter b: "))

temp = a
a = b
b = temp

print("After swapping:")
print("a =", a)
print("b =", b)

hours = int(input("Enter hours: "))#CONVERTING HOURS AND MINUTES TO SECONDS
minutes = int(input("Enter minutes: "))

seconds = (hours * 3600) + (minutes * 60)

print("Total Seconds =", seconds)



num = 1234#Finding the last digit of a number using variables

last_digit = num % 10

print("Last Digit =", last_digit)



num = 1234#removing the last digit of a number using variables

result = num // 10

print("Result =", result)

days = 17#Calculating the number of weeks and remaining days from a given number of days using variables

weeks = days // 7
remaining_days = days % 7

print("Weeks =", weeks)
print("Remaining Days =", remaining_days)

units = int(input("Enter electricity units: "))#Calculating electricity bill using variables

rate = 5
bill = units * rate

print("Electricity Bill =", bill)

