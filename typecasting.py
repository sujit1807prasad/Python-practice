#1. What is Type Casting in Python?
#Type Casting in Python is the process of converting one data type into another data type.

#For example:
#- Integer → String
#- String → Integer
#- Float → Integer
#- Integer → Float
#- List → Tuple
#- Tuple → List
#Type casting is useful when we want to perform operations between different data types or change the format of data.
#Example:
a = 10
b = str(a)

print(a)
print(b)

print(type(a))
print(type(b))
#Explanation:
#- a = 10 stores an integer.
#- str(a) converts the integer into a string.
#- type() tells us the data type of a variable.
#Here, the value is the same, but its data type has changed from int to str.

#2. Types of Type Casting in Python
#Python has two main types of type casting:
#1. Implicit Type Casting

#Automatic conversion

#Python automatically converts one data type into another.


#2. Explicit Type Casting

#Manual conversion

#The programmer manually converts one data type into another using built-in functions.

#3. Implicit Type Casting
#Implicit type casting means Python automatically converts a smaller or compatible data type into another data type when needed.

#Example 1: Integer to Float
a = 10
b = 5.5

result = a + b

print(result)
print(type(result))
#Explanation:
#- a is an integer.
#- b is a float.
#- Python automatically converts a into a float.
#- The final result is 15.5.

#Example 2: Integer and Complex Number

a = 10
b = 2 + 3j

result = a + b

print(result)
print(type(result))
#Python automatically converts the integer into a complex number for the calculation.
#Important: Implicit conversion does not happen for every combination of data types.
#For example:
#a = 10
#b = "20"

#print(a + b)
#Python cannot directly add an integer and a string.

#4. Explicit Type Casting
#Explicit type casting means manually converting one data type into another using built-in Python functions.

#Let's understand all the important conversion functions.
#A. int() – Convert into Integer
#The int() function converts a compatible value into an integer.

#Example 1: Float to Integer
a = 10.8

b = int(a)

print(b)
print(type(b))
#Explanation:int( ) converts the float value 10.8 into an integer by truncating the decimal part, resulting in 10.

#Example 2: String to Integer
a = "100"

b = int(a)

print(b)
print(type(b))
#Example 3: Binary-style integer text
a = "1010"

b = int(a, 2)

print(b)
#Here, 2 tells Python to interpret the string as a binary number.

#B. float() – Convert into Float
#The float() function converts a compatible value into a floating-point number.
#Example 1: Integer to Float
a = 10

b = float(a)

print(b)
print(type(b))

#Example 2: String to Float
a = "25.75"

b = float(a)

print(b)
print(type(b))

#Example 3: Integer String to Float
a = "100"

b = float(a)

print(b)
print(type(b))

#C. str() – Convert into String
#The str() function converts different data types into strings.

#Example 1: Integer to String
a = 100

b = str(a)

print(b)
print(type(b))

#Example 2: Float to String
a = 10.5

b = str(a)

print(b)
print(type(b))

#Example 3: Boolean to String
a = True

b = str(a)

print(b)
print(type(b))

#D. bool() – Convert into Boolean
#The bool() function converts a value into either True or False.

#Example 1:
print(bool(1))
print(bool(0))
print(bool(100))
print(bool(-5))

#Example 2: String to Boolean
print(bool("Hello"))
print(bool(""))
print(bool("False"))
#Important concept:
#- Empty string "" → False
#- Non-empty string "hello" → True
#- String "False" → True
#Python checks whether the string is empty, not whether its text says True or False.

#Example 3: List to Boolean
print(bool([]))
print(bool([1, 2, 3]))

#E. list() – Convert into List
#The list() function converts an iterable into a list.

#Example 1: Tuple to List
a = (10, 20, 30)

b = list(a)

print(b)
print(type(b))

#Example 2: String to List
a = "Python"

b = list(a)

print(b)
print(type(b))

#Example 3: Set to List
a = {1, 2, 3}
b = list(a)
print(b)
print(type(b))
#The order of set elements is not guaranteed.

#F. tuple() – Convert into Tuple
#The tuple() function converts an iterable into a tuple.
a = [10, 20, 30]

b = tuple(a)

print(b)
print(type(b))
#String to Tuple:
a = "Python"

b = tuple(a)

print(b)
print(type(b))

#G. set() – Convert into Set
#The set() function converts an iterable into a set.
#A set stores unique elements and does not guarantee their order.
a=[10,20,20,30,30,10]
b=set(a)
print(b)
print(type(b))
#Notice that duplicate values are automatically removed.

#H. dict() – Convert into Dictionary
#The dict() function converts a sequence of key-value pairs into a dictionary.
a = [("name", "Rahul"), ("age", 20), ("city", "Delhi")]

b = dict(a)

print(b)
print(type(b))
#Each pair contains a key and its corresponding value.

#Important Type Casting Functions – Quick Revision
#Function	Conversion
#int()	Converts to integer
#float()	Converts to float
#str()	Converts to string
#bool()	Converts to boolean
#list()	Converts to list
#tuple()	Converts to tuple
#set()	Converts to set
#dict()	Creates a dictionary from key-value pairs
#complex()	Converts to complex number

#6. Type Casting Between Different Data Types
#Here are some important conversion examples:
# Integer to Float
a = 10
print(float(a))

# Float to Integer
b = 20.75
print(int(b))

# Integer to String
c = 100
print(str(c))

# String to Integer
d = "500"
print(int(d))

# String to Float
e = "12.5"
print(float(e))

# List to Tuple
f = [1, 2, 3]
print(tuple(f))

# Tuple to List
g = (4, 5, 6)
print(list(g))

# List to Set
h = [1, 2, 2, 3]
print(set(h))

#Real-Life Examples of Type Casting
#Example 1: Adding Two Numbers from User Input
a = input("Enter first number: ")
b = input("Enter second number: ")

result =  int(a) + int(b)

print("Addition =", result)

#Why do we use int() here?

#The input() function always returns a string.

#Without type casting, "10" + "20" produces "1020" instead of 30.

#Example 2: Calculate Average Marks
math = int(input("Enter Math marks: "))
english = int(input("Enter English marks: "))
science = int(input("Enter Science marks: "))

total = math + english + science

average = total / 3

print("Total Marks =", total)
print("Average Marks =", average)

#Example 3: Convert Age into String
age = 20

message = "My age is " + str(age)

print(message)

#Example 4: Convert Kilometers into Float
km = input("Enter distance in kilometers: ")

km = float(km)

meters = km * 1000

print("Distance in meters =", meters)
#9. Important Rules of Type Casting
#1. input() always returns a string.
#2. int(10.9) returns 10, not 11.
#3. int("100") is valid.
#4. int("hello") produces ValueError.
#5. float("10.5") returns 10.5.
#6. str(100) returns "100".
#7. bool(0) returns False.
#8. bool("") returns False.
#9. bool("False") returns True.
#10. set() removes duplicate elements.

#8. Type Casting vs Type Conversion
#These two terms are often used interchangeably in Python.
#Type |	Meaning
#Implicit conversion |	Python automatically changes the type
#Explicit conversion (casting)|	Programmer manually changes the type

# Implicit
a = 10
b = 5.5
print(a + b)

# Explicit
x = "100"
y = int(x)
print(y)

 #Advanced practice Example
numbers = ["10", "20", "30", "40", "50"]

result = []

for num in numbers:
    result.append(int(num))

print(result)
print(type(result[0]))