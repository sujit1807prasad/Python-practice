#Tuples =A tuple is a collection of multiple elements stored in a single variable.
#syntax: tuple_name = (value1, value2, value3, ...)
#A tuple can store:
#- Numbers
#- Strings
#- Float values
#- Boolean values
#- Different data types together
#- Other collections such as lists and tuples


student = (101, "Rahul", 85.5, True)#Example of tuple with multiple data types

print(student)

data = (10, 20, 10, "Python", 5.5)#examples incliuding features

print(data)



a = ()#Empty tuple

print(a)
print(type(a))


numbers = (10, 20, 30, 40)#Tuple with numbers

print(numbers)

names = ("Rahul", "Aman", "Rohit")#tuple with strings

print(names)

data = (10, "Python", 20.5, True)#mixed tuple

print(data)


#Method 5: Without parentheses

#Python also allows tuple packing without parentheses.

numbers = 10, 20, 30, 40

print(numbers)
print(type(numbers))


numbers = tuple([10, 20, 30, 40])#Using tuple() constructor to create a tuple from a list

print(numbers)


#Single Element Tuple
#This is a very important concept for beginners.

#To create a tuple containing only one element, you must use a comma.

a = (10,)#Correct way to create a single element tuple

print(a)
print(type(a))

a = (10)#Incorrect way to create a single element tuple

print(type(a))


#. Tuple Indexing
#Indexing means accessing individual elements using their position.

#Python indexing starts from 0.

numbers = (10, 20, 30, 40, 50)#Positive indexing

print(numbers[0])
print(numbers[1])
print(numbers[2])
print(numbers[3])
print(numbers[4])


#Negative indexing

#Negative indexing starts from the right side.

numbers = (10, 20, 30, 40, 50)#Negative indexing
print(numbers[-1])
print(numbers[-2])
print(numbers[-3])


#tuple Slicing
#Slicing means accessing a specific portion of a tuple.

#Syntax: tuple_name[start:stop:step]

numbers = (10, 20, 30, 40, 50, 60)#Example of slicing a tuple

print(numbers[1:4])

numbers = (10, 20, 30, 40, 50, 60)#Examples of slicing a tuple

print(numbers[:3])
print(numbers[2:])
print(numbers[::2])
print(numbers[::-1])


#Tuple is Immutable
#Very Important Concept
#Immutable means we cannot change the elements of a tuple after creating it.

#Example:

numbers = (10, 20, 30, 40)#Example of tuple with numbers#numbers[0] = 100

print(numbers)

#Why?

#Because tuples do not allow direct modification of their elements.

#Compare:

# List
a = [10, 20, 30]
a[0] = 100
print(a)

# Tuple
b = (10, 20, 30)
# b[0] = 100  # Error

#Remember:
#- List = Mutable (changeable)
#- Tuple = Immutable (not directly changeable)

#Tuple Methods
#Python tuples have only two built-in methods.
#1. count()
#The count() method counts how many times an element appears.


#Syntax: tuple.count(element)
#tuple_name.count(value)

numbers = (10, 20, 10, 30, 10, 40)#Example of count() method

result = numbers.count(10)

print(result)


#index()
#The index() method returns the index of the first occurrence of an element.

#Example:

numbers = (10, 20, 30, 40, 50)

result = numbers.index(30)

print(result)

#10. Tuple Built-in Functions
#Python provides several useful functions that work with tuples.
#Function	Purpose
#len()	Counts elements
#max()	Finds maximum
#min()	Finds minimum
#sum()	Adds numeric elements
#sorted()	Returns a sorted list
#any()	Checks if any element is truthy
#all()	Checks if all elements are truthy

#Examples:

numbers = (10, 20, 30, 40, 50)

print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(sorted(numbers))

#Tuple Packing
#Tuple packing means storing multiple values in a single tuple.

#Example:
student = (101, "Sujit", 85.5, "BCA")#Example of tuple packing
print(student)

#Tuple Unpacking
#Tuple unpacking means assigning tuple elements to separate variables.

#Example:
student = (101, "Sujit", 85.5, "BCA")
roll_no, name, marks, course = student

print(roll_no)
print(name)
print(marks)
print(course)

#Important rule: The number of variables must match the number of tuple elements, unless you use starred unpacking.

#Another example:
a,b,c=(10,20,30)
print("A=",a)
print("B=",b)
print("C=",c)

#Advanced Tuple Unpacking (* Operator)
#The * operator collects multiple remaining values into a list.

#Example:

numbers = (10, 20, 30, 40, 50, 60)

a, *b, c = numbers

print(a)
print(b)
print(c)

#Another example:
numbers = (10, 20, 30, 40, 50)

first, *middle = numbers

print(first)
print(middle)

#Looping Through a Tuple
#You can access every tuple element using loops.

#Method 1: Using for loop

numbers = (10, 20, 30, 40, 50)

for x in numbers:
    print(x)

#Method 2: Using while loop
numbers = (10, 20, 30, 40, 50)

i = 0

while i < len(numbers):
    print(numbers[i])
    i += 1

#Method 3: Using enumerate()
#The enumerate() function gives both the index and value.

names = ("Rahul", "Aman", "Rohit")
for index, name in enumerate(names):    
 print(index, name)

 #Checking Elements in a Tuple
#You can use the in and not in operators.

#Example:

numbers = (10, 20, 30, 40, 50)

print(30 in numbers)
print(100 in numbers)
print(100 not in numbers)

#Tuple Concatenation
#Concatenation means joining two or more tuples.

#We use the + operator.

#Example:
a = (10, 20, 30)
b = (40, 50, 60)

result = a + b

print(result)

#Another example:
fruits = ("Apple", "Banana")
vegetables = ("Potato", "Tomato")

result = fruits + vegetables

print(result)

#Tuple Repetition
#You can repeat tuple elements using the * operator.

#Example:

numbers = (10, 20, 30)
result = numbers * 3
print(result)

#Nested Tuples
#A nested tuple means a tuple inside another tuple.
data = (
    (101, "Rahul"),
    (102, "Aman"),
    (103, "Rohit")
)

print(data)
#Accessing nested tuple elements:
students = (
    (101, "Rahul", 85),
    (102, "Aman", 90),
    (103, "Rohit", 75)
)

print(students[0])
print(students[0][1])
print(students[1][2])
#Explanation:
#- students[0] accesses the first inner tuple.
#- students[0][1] accesses Rahul.
#- students[1][2] accesses Aman's marks.

#Converting List into Tuple
#You can convert a list into a tuple using tuple().

numbers = [10, 20, 30, 40]

result = tuple(numbers)

print(result)
print(type(result))

#Converting Tuple into List
#You can convert a tuple into a list using list().
numbers = (10, 20, 30, 40)

result = list(numbers)

print(result)
print(type(result))

#Why convert a tuple into a list?

#Because tuples are immutable, but lists are mutable.

#If you need to add, remove or modify elements, you can convert the tuple into a list.

#Example:

numbers = (10, 20, 30)

temp = list(numbers)

temp.append(40)

numbers = tuple(temp)

print(numbers)

#Can We Change a Tuple Indirectly?
#A tuple itself is immutable, but it can contain a mutable object such as a list.
data = (10, 20, [30, 40])

data[2].append(50)

print(data)
#Why does this work?

#Because:
#- The tuple structure cannot be changed.
#- The list inside the tuple is mutable.
#- We modified the list, not the tuple element itself.
#However, you cannot replace data[2] with a different object.

#Tuple Comparison
#Python allows you to compare tuples using comparison operators.

#Example:
a = (10, 20, 30)
b = (10, 20, 40)

print(a == b)
print(a != b)
print(a < b)
#Python compares tuples element by element, starting from the first position. It stops when it finds a difference.

#Tuple Sorting
#You can sort tuple elements using sorted().
numbers = (50, 10, 40, 20, 30)

result = sorted(numbers)

print(result)

#For descending order:
numbers = (50, 10, 40, 20, 30)

result = sorted(numbers, reverse=True)

print(result)
#Remember: sorted() returns a list. To get a tuple:
numbers = (50, 10, 40, 20, 30)
result = tuple(sorted(numbers))
print(result)




#Now let's practice actual Python programs. These programs will improve your logical thinking.
#Program 1: Print all elements of a tuple

numbers = (10, 20, 30, 40, 50)
for x in numbers:
    print(x)

#Program 2: Find the sum of tuple elements
numbers = (10, 20, 30, 40, 50)

total = 0

for x in numbers:
    total += x

print("Sum =", total)

#Program 3: Find the largest element
numbers = (10, 50, 30, 80, 20)

largest = numbers[0]

for x in numbers:
    if x > largest:
        largest = x

print("Largest =", largest)

#Program 4: Find the smallest element
numbers = (10, 50, 30, 80, 20)

smallest = numbers[0]

for x in numbers:
    if x < smallest:
        smallest = x

print("Smallest =", smallest)

#Program 5: Count even and odd numbers
numbers = (10, 15, 20, 25, 30, 35)

even = 0
odd = 0

for x in numbers:
    if x % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers =", even)
print("Odd numbers =", odd)

#Program 6: Search an element in a tuplenumbers = (10, 20, 30, 40, 50)

search = 30

if search in numbers:
    print("Element Found")
else:
    print("Element Not Found")

#Program 7: Count occurrences of an element
numbers = (10, 20, 10, 30, 10, 40)

count = 0

for x in numbers:
    if x == 10:
        count += 1

print("Occurrences =", count)

#Program 8: Reverse a tuple
numbers = (10, 20, 30, 40, 50)

reverse = numbers[::-1]

print(reverse)

#Program 9: Remove duplicates from a tuple
numbers = (10, 20, 10, 30, 20, 40)

result = tuple(dict.fromkeys(numbers))

print(result)
#This keeps the first occurrence of each element and preserves order.

#Program 10: Find the second largest unique number
numbers = (10, 50, 30, 80, 50, 20)

unique = sorted(set(numbers))

if len(unique) >= 2:
    print("Second Largest =", unique[-2])
else:
    print("Second largest does not exist")

#Program 11: Separate positive and negative numbers
numbers = (10, -20, 30, -40, 50, -60)

positive = []
negative = []

for x in numbers:
    if x > 0:
        positive.append(x)
    elif x < 0:
        negative.append(x)

print("Positive =", tuple(positive))
print("Negative =", tuple(negative))

#Program 12: Find common elements between two tuples
a = (10, 20, 30, 40)
b = (30, 40, 50, 60)

common = tuple(x for x in a if x in b)

print(common)

#Program 13: Swap two tuples
a = (10, 20, 30)
b = (40, 50, 60)

a, b = b, a

print("A =", a)
print("B =", b)

#Program 14: Find the frequency of every element
numbers = (10, 20, 10, 30, 20, 10)

for x in dict.fromkeys(numbers):
    print(x, "=", numbers.count(x))

#Program 15: Sort a tuple of tuples by marks
students = (
    ("Rahul", 85),
    ("Aman", 95),
    ("Rohit", 75),
    ("Karan", 90)
)

result = tuple(sorted(students, key=lambda x: x[1]))

print(result)
#This uses lambda to sort students according to their marks.

#Difference Between List and Tuple
#List	Tuple
#Uses []	Uses ()
#Mutable	Immutable
#More built-in methods	Only two built-in methods
#Generally uses more memory	Generally uses less memory
#Suitable for changeable data	Suitable for fixed data
#Cannot be dictionary key	Can be dictionary key if all elements are hashable

# List
a = [10, 20, 30]
a.append(40)

# Tuple
b = (10, 20, 30)
# b.append(40)  # Error

print(a)
print(b)

#Advanced Tuple Concepts
#These concepts are useful when you start working on bigger Python projects.

#A. Tuple as a dictionary key
#Tuples containing only hashable elements can be used as dictionary keys.

locations = {
    (10, 20): "Point A",
    (30, 40): "Point B"
}

print(locations[(10, 20)])

#B. Using zip() with tuples
#The zip() function combines corresponding elements from multiple iterables.
names = ("Rahul", "Aman", "Rohit")
marks = (85, 90, 75)

result = tuple(zip(names, marks))

print(result)

#C. Using map() with tuples
#The map() function applies a function to every element.
numbers = (1, 2, 3, 4, 5)

result = tuple(map(lambda x: x * x, numbers))

print(result)

#D. Using filter() with tuples
#The filter() function selects elements that satisfy a condition.
numbers = (10, 15, 20, 25, 30, 35)

result = tuple(filter(lambda x: x % 2 == 0, numbers))

print(result)

#E. Using any() and all()
#any() returns True if at least one element is truthy.

#all() returns True if every element is truthy.

a = (0, 10, 20)
b = (10, 20, 30)

print(any(a))
print(all(a))
print(any(b))
print(all(b))

#Time Complexity of Tuple Operations
#Time complexity helps you understand how efficiently Python performs operations.
#Operation	Time complexity
#Access by index	O(1)
#Slicing	O(k), where k is the slice length
#Search using in	O(n)
#count()	O(n)
#index()	O(n)
#Concatenation	O(n + m)
#Iteration	O(n)
#len()	O(1)

#Here, n and m represent the number of elements in the tuples.

#29. Real-Life Uses of Tuples
#Where do we use tuples in actual Python programming?
#1. Student records: Store roll number, name and marks.
#2. Coordinates: Store latitude and longitude.
#3. Database records: Represent a row of data.
#4. Returning multiple values: Functions can return multiple results as a tuple.
#5. Dictionary keys: Use hashable tuples for compound keys.
#6. Fixed configurations: Store settings that should not be changed.
#Example: Student record
student = (101, "Rahul", "BCA", 85)

roll, name, course, marks = student

print("Roll No:", roll)
print("Name:", name)
print("Course:", course)
print("Marks:", marks)