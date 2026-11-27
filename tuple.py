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

numbers = (10, 20, 30, 40)#Example of tuple with numbers

numbers[0] = 100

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









