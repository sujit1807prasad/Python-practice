'''A Dictionary in Python is a built-in data type used to store data in key-value pairs.

It is one of the most important Python data structures. Dictionaries are useful when you want to store and access data using unique keys instead of indexes.

1. What is a Dictionary?
A dictionary stores information in the following format:'''
student = {
    "name": "Sujit",
    "age": 20,
    "course": "BCA",
    "language": "Python"
}

print(student)
'''Here:
- "name" is a key.
- "Sujit" is its value.
- "age" is a key.
- 20 is its value.'''

'''2. Features of Dictionaries
1. Dictionaries store data in key-value pairs.
2. Dictionaries are mutable (changeable).
3. Keys must be unique.
4. Values can be duplicated.
5. Dictionaries maintain insertion order (Python 3.7+).
6. Keys must be hashable, such as strings, numbers, or tuples containing hashable elements.
7. Values can be of any data type.'''

'''3. How to Create a Dictionary
There are different ways to create dictionaries.

Method 1: Using curly braces {}'''
student = {
    "name": "Rahul",
    "age": 21,
    "city": "Delhi"
}

print(student)

#Method 2: Using dict()
student = dict(name="Rahul", age=21, city="Delhi")

print(student)
#Method 3: Creating an empty dictionary
student = {}

student["name"] = "Rahul"
student["age"] = 21

print(student)

'''4. Accessing Dictionary Elements
You can access dictionary values using their keys.

Example 1: Using square brackets'''
student = {
    "name": "Sujit",
    "age": 20,
    "course": "BCA"
}

print(student["name"])
print(student["age"])

#Example 2: Using get()
student = {
    "name": "Sujit",
    "age": 20
}

print(student.get("name"))
print(student.get("city"))

'''Difference between [] and get():
Square brackets	get()
"student[""name""]"	"student.get(""name"")"
Raises KeyError if key doesn't exist	Returns None by default
Direct access	Safe access

You can also provide a default value:'''
print(student.get("city", "Not Found"))

'''5. Adding Elements to a Dictionary
You can add new key-value pairs using assignment.'''
student = {
    "name": "Sujit",
    "age": 19
}

student["city"] = "Sambalpur"
student["course"] = "BCA"

print(student)
'''6. Updating Dictionary Elements
Use assignment or the update() method.

Example 1: Updating one value'''
student = {
    "name": "Sujit",
    "age": 20
}

student["age"] = 19

print(student)

'''Example 2: Using update()'''
student = {
    "name": "Sujit",
    "age": 20
}

student.update({"age": 19, "city": "Delhi"})

print(student)

'''7. Removing Elements from a Dictionary
Python provides several methods to remove dictionary elements.

1. pop()

Removes the specified key and returns its value.'''
student = {
    "name": "Sujit",
    "age": 20,
    "city": "Delhi"
}

student.pop("age")

print(student)

'''2. popitem()

Removes and returns the last inserted key-value pair.'''
student = {
    "name": "Sujit",
    "age": 20
}

student.popitem()

print(student)

'''3. del keyword'''
student = {
    "name": "Sujit",
    "age": 20
}

del student["age"]

print(student)

'''4. clear()

Removes all dictionary elements.'''
student = {
    "name": "Sujit",
    "age": 20
}

student.clear()

print(student)

'''8. Important Dictionary Methods
These are the most important methods you should learn.
Method |	Purpose
keys() |	Returns all keys
values() |	Returns all values
items() |	Returns key-value pairs
get() |	Accesses a value safely
update() |	Adds or updates elements
pop() |	Removes a specified key
popitem() |	Removes the last inserted pair
clear() |	Removes all elements
copy() |	Creates a shallow copy
setdefault() |	Returns a value or inserts a default
fromkeys() |	Creates a dictionary from given keys'''

'''Examples of important methods
keys()'''
student = {"name": "Sujit", "age": 19}

print(student.keys())
print(student.values())
print(student.items())

#setdefault()
student = {"name": "Sujit"}

student.setdefault("age", 19)

print(student)

#fromkeys()
keys = ["name", "age", "city"]

student = dict.fromkeys(keys, None)

print(student)

'''9. Looping Through a Dictionary
You can use loops to access dictionary elements.

Example 1: Loop through keys'''
student = {
    "name": "Sujit",
    "age": 19,
    "course": "BCA"
}

for key in student:
    print(key)

'''Example 2: Loop through values'''
student = {
    "name": "Sujit",
    "age": 19,
    "course": "BCA"
}
for value in student.values():
    print(value)

'''Example 3: Loop through keys and values'''
student = {
    "name": "Sujit",
    "age": 19,
    "course":"BCA"
}
for key, value in student.items():
    print(key, ":", value)