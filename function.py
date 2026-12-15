'''A function in Python is a reusable block of code that performs a particular task. Instead of writing the same code again and again, we can create a function and call it whenever required.

Functions help us write programs that are:
- Easy to understand.
- Easy to maintain.
- Reusable.
- Organized.
- Less repetitive.
Let's learn Python functions from beginner to advanced level with syntax, examples, outputs, and practice programs.'''
#1. What is a Function in Python?
#A function is a block of code that executes when it is called.
def sum(a,b):
    s=a+b
    return s
print(sum(10,20))
print(sum(30,40))
print(sum(50,60))
'''Explanation:
- def – Keyword used to define a function.
- sum – Name of the function.
- () – Parentheses used for parameters.
- : – Indicates the beginning of the function body.
- return – Statement used to return a value from the function.
- sum() – Function call.
Remember: Defining a function does not execute it. You must call it.'''
#2. Syntax of a Function
'''def function_name(parameters):
    # Function body
    statements
    return value

function_name(arguments)'''
'''Let's understand the components:
Component	Meaning
def|	Defines a function
Function name|	Name used to call the function
Parameters	|Inputs received by the function
Function body|	Code executed by the function
return|	Sends a result back
Function call	|Executes the function'''
def print_hello():
    print("Hello, World!")

print_hello()  # Calling the function to execute it
print_hello()  # Calling the function again to execute it
print_hello()  # Calling the function a third time to execute it
print_hello()  # Calling the function a fourth time to execute it
print_hello()  # Calling the function a fifth time to execute it

'''3. Types of Functions in Python
Python functions can be classified into two main categories.
Types of Functions
Functions in Python

Built-in Functions

Already available in Python.
- print()
- len()
- sum()
- max()

User-defined Functions

Created by programmers.
- greet()
- add()
- calculate()'''

#A. Built-in Functions
#Built-in functions are already provided by Python.
#Examples:
numbers = [10, 20, 30, 40]

print(len(numbers))
print(max(numbers))
print(min(numbers))
'''Some important built-in functions:
Function |	Purpose
print()	|Displays output
input()	|Takes user input
len()	|Returns length
type()	|Returns data type
sum()	|Calculates total
max()	|Finds maximum
min()	|Finds minimum
range()	|Generates a sequence
sorted()	|Sorts values
abs()	|Returns absolute value'''

'''B. User-defined Functions
User-defined functions are created by programmers using the def keyword.'''
def add():
    a = 10
    b = 20
    print(a + b)

add()
'''4. Function Without Parameters
A function without parameters does not receive any input.

Example:'''
def welcome():
    print("Welcome to Python Programming")

welcome()
#Another example:
def student():
    print("Name: Rahul")
    print("Course: BCA")
    print("Subject: Python")

student()
'''5. Function With Parameters
Parameters allow us to pass information into a function.

Example:'''
def greet(name):
    print("Hello", name)

greet("Rahul")
greet("Amit")
greet("Sujit")

'''Explanation:
- name is a parameter.
- "Rahul" is an argument.
- The function receives the argument and uses it.
Difference between Parameter and Argument
Parameter	Argument
Variable in function definition	Actual value passed
Receives data	Supplies data
Example: name	Example: "Rahul"'''

'''6. Function With Multiple Parameters
A function can accept multiple parameters.'''
def add(a, b):
    print("Addition =", a + b)

add(10, 20)
add(50, 30)
#Another example:
def student(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

student("Rahul", 20, "BCA")
'''7. Return Statement in Python
The return statement is used to send a result from a function back to the place where it was called.

Example:'''
def add(a, b):
    return a + b

result = add(10, 20)

print(result)
'''Important difference between print and return:
print()|	return
Displays output	|Sends a value back
Mainly used for displaying|	Used for further calculations
Does not return the displayed value	|Returns the specified value'''

#Example:
def square(n):
    return n * n

answer = square(5)

print("Square =", answer)
print("Double =", answer * 2)
'''What happens if we don't write return?
Python automatically returns None when a function finishes without an explicit return value.'''
def hello():
    print("Hello Python")

result = hello()

print(result)
'''8. Types of User-defined Functions Based on Arguments and Return Values
There are four common combinations.

Type 1: No arguments and no return value'''
def add():
    a = 10
    b = 20
    print(a + b)

add()
#Type 2: Arguments but no return value
def add(a, b):
    print(a + b)

add(10, 20)
#Type 3: No arguments but return value
def add():
    a = 10
    b = 20
    return a + b

result = add()
print(result)
#Type 4: Arguments and return value
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
'''9. Types of Function Arguments
Python supports different ways of passing arguments.
//A. Positional Arguments.
Values are assigned according to their position.'''
def student(name, age):
    print(name)
    print(age)

student("Rahul", 20)
#Here, the first argument goes to name and the second goes to age.
'''B. Keyword Arguments
We pass values using parameter names.'''
def student(name, age):
    print("Name:", name)
    print("Age:", age)

student(age=20, name="Rahul")
#Notice that the order does not matter when using keyword arguments.
'''C. Default Arguments
A default argument has a predefined value.'''
def greet(name="Student"):
    print("Hello", name)

greet()
greet("Rahul")
#If no argument is passed, Python uses the default value.
'''D. Variable-length Arguments (*args)
Sometimes we don't know how many arguments will be passed.

We can use *args to accept multiple positional arguments.'''
'''def add(*numbers):
 print(sum(numbers))

#add(10, 20)
add(10, 20, 30)
add(10, 20, 30, 40)'''
#Important: *args collects arguments into a tuple.
def show(*args):
    print(args)
    print(type(args))

show(10, 20, 30, 40)
'''E. Keyword Variable-length Arguments (**kwargs)
**kwargs accepts multiple keyword arguments.'''
def student(**details):
    print(details)

student(name="Rahul", age=20, course="BCA")
#Example:
def student(**details):
    for key, value in details.items():
        print(key, "=", value)

student(name="Rahul", age=20, course="BCA")
'''Difference between *args and **kwargs
*args |	**kwargs
Accepts multiple positional arguments |	Accepts multiple keyword arguments
Creates a tuple |	Creates a dictionary
Uses one * |	Uses two **'''

'''10. Scope of Variables in Python
Scope means the area of a program where a variable can be accessed.

Python mainly follows four types of scope, commonly remembered using the LEGB rule.
- Local
- Enclosing
- Global
- Built-in'''
#A. Local Variable
#A variable created inside a function is called a local variable.
def show():
    x = 100
    print(x)

show()
#The variable x is local to the function.
'''B. Global Variable
A variable created outside a function is called a global variable.'''
x = 100

def show():
    print(x)

show()
print(x)
'''C. Global Keyword
The global keyword allows a function to reassign a global variable.'''
x = 10

def change():
    global x
    x = 50

change()

print(x)
'''D. Enclosing Scope and nonlocal Keyword
An enclosing variable belongs to an outer function.

The nonlocal keyword allows an inner function to modify that variable.'''
def outer():
    x = 10

    def inner():
        nonlocal x
        x = 50

    inner()
    print(x)

outer()
'''11. Lambda Function in Python
A lambda function is a small anonymous function created using the lambda keyword.

It can contain only one expression.'''
#Syntax:
#lambda arguments: expression
#Example:
square = lambda x: x * x

print(square(5))
#Another example:
add = lambda a, b: a + b

print(add(10, 20))
#Lambda with Multiple Arguments
multiply = lambda a, b, c: a * b * c

print(multiply(2, 3, 4))
#Lambda with Conditional Expression
check = lambda n: "Even" if n % 2 == 0 else "Odd"

print(check(10))
print(check(7))

'''12. Recursion in Python
Recursion means a function calling itself.

A recursive function must have a base case that stops further recursive calls.

Example: Factorial of a number.

Factorial:
5! = 5 \times 4 \times 3 \times 2 \times 1 = 120'''
#Python program:
def factorial(n):

    if n == 0 or n == 1:
        return 1

    else:
        return n * factorial(n - 1)

print(factorial(5))
'''How it works:factorial(5)
5 * factorial(4)
5 * 4 * factorial(3)
5 * 4 * 3 * factorial(2)
5 * 4 * 3 * 2 * factorial(1)
120'''

#Another Example: Sum of natural numbers.
def total(n):

    if n == 0:
        return 0

    return n + total(n - 1)

print(total(5))
'''13. Higher-order Functions
A higher-order function is a function that accepts another function as an argument or returns a function.

Python provides useful higher-order functions such as:
- map()
- filter()
- sorted()
- reduce() (from functools)'''
'''A. map() Function
The map() function applies a function to every element of an iterable.

Example:'''
numbers = [1, 2, 3, 4, 5]

def square(n):
    return n * n

result = map(square, numbers)

print(list(result))
'''B. filter() Function
The filter() function selects elements that satisfy a condition.'''
numbers = [1, 2, 3, 4, 5, 6]

def even(n):
    return n % 2 == 0

result = filter(even, numbers)

print(list(result))

'''C. reduce() Function
The reduce() function repeatedly combines elements to produce a single result.

It is available in the functools module.'''
from functools import reduce

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda a, b: a + b, numbers)

print(result)
'''Difference between map(), filter(), and reduce()
Function |	Purpose
map() |	Transforms every element
filter()  |	Selects matching elements
reduce()  |	Combines elements into one result'''

'''14. Function Returning Multiple Values
Python allows a function to return multiple values.'''
def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication

x, y, z = calculate(20, 10)

print("Addition:", x)
print("Subtraction:", y)
print("Multiplication:", z)
#Technically, Python packs these returned values into a tuple.

'''15. Nested Functions
A function defined inside another function is called a nested function.

Example:'''
def outer():

    print("This is outer function")

    def inner():
        print("This is inner function")

    inner()

outer()
#Nested functions are useful for organizing related operations and creating closures.
'''16. Closures in Python
A closure is an inner function that remembers variables from its enclosing function, even after the outer function has finished executing.

Example:'''
def outer(x):

    def inner(y):
        return x + y

    return inner

result = outer(10)

print(result(20))
#Here, the inner function remembers the value of x, which is 10.
'''17. Decorators in Python
A decorator is a function that modifies or extends the behavior of another function without directly changing its original code.

Decorators use the @ symbol.

Example:'''
def my_decorator(func):

    def wrapper():
        print("Before function")

        func()

        print("After function")

    return wrapper


@my_decorator
def hello():
    print("Hello Python")


hello()
'''Explanation:
1. my_decorator() receives another function.
2. wrapper() adds extra behavior.
3. @my_decorator applies the decorator to hello().
4. Calling hello() executes the wrapper.
Decorators are commonly used in logging, authentication, timing, and framework development.'''

'''18. Generator Functions in Python
A generator function uses the yield keyword instead of returning all results at once.

It produces values one at a time.

Example:'''
def numbers():

    yield 1
    yield 2
    yield 3
    yield 4

result = numbers()

for n in result:
    print(n)
'''Difference between return and yield
return |	yield
Returns a value and ends the function |	Produces a value and pauses the function
Does not resume that function call|	Can resume from where it paused
Common in normal functions |	Used in generators

Generators are useful when processing large amounts of data because they produce values on demand.'''

'''19. Docstrings in Python
A docstring is a string used to explain the purpose of a function.

It is written inside triple quotation marks.

Example:'''
def add(a, b):
    """This function adds two numbers."""
    return a + b

print(add(10, 20))

print(add.__doc__)
#Docstrings help programmers understand how a function works.

'''20. Function Annotations
Function annotations allow us to indicate the expected types of parameters and return values.

Example:'''
def add(a: int, b: int) -> int:
    return a + b
print(add(10, 20))
'''Here:
- a: int suggests that a should be an integer.
- b: int suggests that b should be an integer.
- -> int suggests that the function returns an integer.
Note: Annotations do not automatically enforce types in Python.'''

'''21. Exception Handling Inside Functions
We can use try and except inside a function to handle errors.

Example:'''
def divide(a, b):

    try:
        return a / b

    except ZeroDivisionError:
        return "Cannot divide by zero"


print(divide(10, 2))
print(divide(10, 0))
'''This prevents the program from stopping unexpectedly because of division by zero.'''

'''22. Passing a Function as an Argument
In Python, functions are first-class objects. This means we can pass functions to other functions.

Example:'''
def square(n):
    return n * n

def calculate(func, value):
    return func(value)

result = calculate(square, 5)

print(result)
'''Here, the square function is passed as an argument to calculate, which then calls it with the value 5.
Here, square is passed as an argument to calculate, which then calls it with the value 5. This allows for flexible and reusable code.'''

'''23. Function Aliasing
We can assign a function to another variable and call it using that variable.

Example:'''
def greet():
    print("Hello Python")

message = greet

message()
'''Both greet and message refer to the same function object.'''

'''24. Practical Real-world Example
Let's create a simple calculator using functions.'''
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):

    if b == 0:
        return "Cannot divide by zero"

    return a / b


print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice: "))

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if choice == 1:
    print("Result:", add(a, b))

elif choice == 2:
    print("Result:", subtract(a, b))

elif choice == 3:
    print("Result:", multiply(a, b))

elif choice == 4:
    print("Result:", divide(a, b))

else:
    print("Invalid choice")
'''This program demonstrates how functions make a large program easier to organize and maintain.'''