'''A Set in Python is a built-in data type used to store multiple unique elements in a single variable.

The most important feature of a set is that it does not allow duplicate elements.

Sets are useful when you want to:
- Remove duplicate values.
- Store unique items.
- Perform mathematical set operations.
- Find common elements between two collections.
- Find differences between collections.'''
'''1. What is a Set in Python?
A set is an unordered collection of unique elements.

Example:'''
numbers = {10, 20, 30, 40, 50}

print(numbers)
'''Explanation:
- {} – Curly brackets are used to create a set.
- 10, 20, 30, 40, 50 – Elements of the set.
- Each element must be unique.
- Elements do not have a guaranteed order.'''

'''2. Important Characteristics of Sets
Python sets have the following properties:
Property	Description
Unordered	Elements have no guaranteed position
Unique	Duplicate elements are removed
Mutable	We can add or remove elements
No indexing	Cannot access elements using indexes
No slicing	Slicing is not supported
Heterogeneous	Can contain different data types
Hashable elements	Elements must be hashable
Example:'''
data = {10, 20, 30, 10, 20, 40}

print(data)
'''Notice that duplicate values are automatically removed.'''

'''3. How to Create a Set
There are two common ways to create a set.

Method 1: Using Curly Brackets'''
fruits = {"apple", "banana", "mango"}

print(fruits)
print(type(fruits))
#Method 2: Using set() Constructor
numbers = set([10, 20, 30, 40])

print(numbers)
print(type(numbers))
#The set() constructor can convert other iterables into sets.
name = set("python")

print(name)

'''4. Empty Set in Python
This is a very important concept for beginners.

If you write:'''
a = {}

print(type(a))
#It creates an empty dictionary, not a set.
'''To create an empty set, use:'''
a = set()
print(type(a))
#Use set() to create an empty set.
'''5. Creating Sets with Different Data Types
Sets can contain different types of hashable elements.

Example:'''
data = {10, 20.5, "Python", True}

print(data)
#Important: In Python, True and 1 are considered equal in sets. Similarly, False and 0 are equal.
data = {10, 20, True, 1, False, 0}

print(data)
'''6. Duplicate Elements in Sets
Sets automatically remove duplicate elements.

Example:'''
data = {10, 20, 30, 10, 20, 40}

print(data)
'''Practical Example:

Suppose you have a list containing duplicate numbers.'''
numbers = [10, 20, 30, 10, 20, 40]
unique_numbers = set(numbers)

print(unique_numbers)
#This is one of the most useful applications of sets.
'''7. Accessing Elements in a Set
Unlike lists and tuples, sets do not support indexing.

Example:'''
numbers = {10, 20, 30, 40}

#print(numbers[0])
'''Why?

Because sets are unordered collections and do not provide positional indexing.'''
#How to access set elements?
#We can use a for loop.
numbers = {10, 20, 30, 40}

for num in numbers:
    print(num)

'''8. Length of a Set – len()
The len() function returns the number of unique elements in a set.

Example:'''
numbers = {10, 20, 30, 40, 50}

print(len(numbers))
#Another example:
numbers = {10, 20, 30, 10, 20}

print(len(numbers))
'''9. Adding Elements to a Set
Python provides two important methods to add elements.
A. add()
The add() method adds one element to a set.

Syntax:'''
#set_name.add(element)
#Example:
fruits = {"apple", "banana", "mango"}

fruits.add("orange")

print(fruits)
#Adding an existing element does not create a duplicate.
numbers = {10, 20, 30}

numbers.add(20)

print(numbers)
'''B. update()
The update() method adds multiple elements from an iterable.

Example:'''
numbers = {10, 20, 30}

numbers.update([40, 50, 60])

print(numbers)
#You can also update using another set.
fruits = {"apple", "banana"}
more_fruits = {"mango", "orange"}
fruits.update(more_fruits)
print(fruits)

'''Difference between add() and update()
add() |	update()
Adds one element |	Adds elements from an iterable
s.add(10) |	s.update([10, 20])
Accepts one element  |	Accepts one or more iterables'''

'''10. Removing Elements from a Set
Python provides several methods to remove elements.
A. remove()
Removes a specified element.'''
numbers = {10, 20, 30, 40}

numbers.remove(20)

print(numbers)
#Important: If the element does not exist, remove() raises a KeyError.
'''B. discard()
Removes an element if it exists.'''
numbers = {10, 20, 30}

numbers.discard(20)

print(numbers)

numbers.discard(100)

print(numbers)
#Unlike remove(), discard() does not raise an error if the element is missing.
'''C. pop()
Removes and returns an arbitrary element.'''
numbers = {10, 20, 30, 40}

x = numbers.pop()

print("Removed:", x)
print("Remaining:", numbers)
#Output will vary because the removed element is not predictable.

'''D. clear()
Removes all elements from a set.'''
numbers = {10, 20, 30}

numbers.clear()

print(numbers)
'''Difference between remove(), discard(), pop(), and clear()
Method |	Purpose
remove(x) |	Removes x; raises error if missing
discard(x) |	Removes x; no error if missing
pop() |	Removes and returns an arbitrary element
clear() |	Removes all elements'''

'''8. Set Operations (Very Important)
Set operations are one of the most important topics in Python.

Python supports mathematical set operations such as:
1. Union
2. Intersection
3. Difference
4. Symmetric Difference
Let's understand each one.

A. Union ( | )
Union combines all unique elements from two sets.

Example:'''
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = A | B

print(result)
#You can also use the union() method.
'''result = A.union(B)

print(result)'''

'''B. Intersection ( & )
Intersection returns only the common elements between two sets.

Example:'''
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = A & B

print(result)
#You can also use the intersection() method.
'''result = A.intersection(B)

print(result)'''

'''C. Difference ( - )
Difference returns elements that exist in the first set but not in the second set.

Example:'''
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = A - B

print(result)
#Reverse difference:
#print(B - A)

'''Using the method:
result = A.difference(B)
print(result)'''

'''D. Symmetric Difference ( ^ )
Returns elements that are present in either set, but not in both.

Example:'''
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = A ^ B

print(result)
'''Using the method:
result = A.symmetric_difference(B)
print(result)
'''

'''Operation	Symbol	Result
Union	\|	All unique elements
Intersection	&	Common elements
Difference	-	Elements in first set only
Symmetric Difference	^	Elements not common'''

'''9. Membership Operators in Sets
Membership operators check whether an element exists in a set.

Two operators:
- in
- not in
Example:'''

fruits = {"apple", "banana", "mango"}

print("apple" in fruits)
print("orange" in fruits)
print("orange" not in fruits)
#These operators are useful for checking whether a particular value exists.

'''10. Set Comparison Methods
Python provides methods to compare two sets.

A. issubset()
Checks whether all elements of one set exist in another set.'''
A = {1, 2}
B = {1, 2, 3, 4}

print(A.issubset(B))
'''Symbol: <='''
#print(A <= B)

'''B. issuperset()
Checks whether a set contains all elements of another set.'''
A = {1, 2, 3, 4}
B = {1, 2}

print(A.issuperset(B))
'''Symbol: >='''
#print(A >= B)

'''C. isdisjoint()
Checks whether two sets have no common elements.'''
A = {1, 2, 3}
B = {4, 5, 6}
print(A.isdisjoint(B))
'''Summary
Method |	Meaning
issubset() |	Checks subset
issuperset() |	Checks superset
isdisjoint() |	Checks whether sets have no common elements'''

'''11. Set Length and Copy

len()
Returns the total number of elements.'''
fruits = {"apple", "banana", "mango"}
print(len(fruits))

'''copy()
Creates a shallow copy of a set.'''
fruits = {"apple", "banana", "mango"}
fruits_copy = fruits.copy()
print(fruits_copy)
#Changing B does not change A.

'''12. Frozen Sets (Advanced)
A frozenset is an immutable version of a set.

It means you cannot add or remove elements after creating it.

Example:'''
numbers = frozenset([10, 20, 30, 40])

print(numbers)
print(type(numbers))
#Trying to add an element:
#numbers.add(50)
#Because frozen sets cannot be modified.

'''Difference between set and frozenset:
Set |	Frozenset
Mutable |	Immutable
Supports add() |	Does not support add()
Supports remove() |	Does not support remove()
Cannot be a dictionary key |	Can be a dictionary key
Elements must be hashable  |	Elements must be hashable'''

'''13. What Data Types Can a Set Store?
A set can store different types of immutable and hashable values.

Example:'''
data={10,20.5,"Python",True}
print(data)

#You can also store tuples:
data = {10, 20, (30, 40)}

print(data)
#But you cannot store lists, dictionaries, or sets inside a set because they are unhashable.
#data = {10, 20, [30, 40]}
#Important: Tuples are allowed only when all their elements are hashable.

'''14. Set Comprehension (Advanced)
Set comprehension provides a short way to create sets.

Syntax:'''
#{expression for item in iterable if condition}
#Example 1: Create squares.
squares = {x**2 for x in range(1, 6)}

print(squares)

#Example 2: Even numbers.
even = {x for x in range(1, 11) if x % 2 == 0}

print(even) 

#Example 3: Convert names to uppercase.
names = {"rahul", "amit", "sujit"}

upper_names = {name.upper() for name in names}

print(upper_names)

'''15. Nested Sets
Python does not allow a set to contain another regular set because regular sets are mutable.

Incorrect:'''
#A = {1, 2, {3, 4}}
#Correct:
'''A = {1, 2, frozenset({3, 4})}

print(A)'''
#Here, frozenset can be stored inside another set because it is immutable and hashable.

'''16. Important Built-in Functions Used with Sets
Function  |	Description
len() |	Returns number of elements
max() |	Returns maximum element
min() |	Returns minimum element
sum() |	Returns sum of numeric elements
sorted()  |	Returns a sorted list
any() |	True if at least one element is truthy
all() |	True if all elements are truthy
set() |	Creates a set
frozenset() |	Creates an immutable set'''

numbers = {10, 20, 30, 40}

print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(sorted(numbers))

#Remember: sorted() returns a list, not a set.
'''17. Difference Between List, Tuple, Set and Dictionary
This is a very important interview and examination question.
Feature	List	Tuple	Set	Dictionary
Syntax	[]	()	{}	{key: value}
Ordered	Yes	Yes	No	Yes
Mutable	Yes	No	Yes	Yes
Duplicates	Allowed	Allowed	Not allowed	Keys cannot duplicate
Indexing	Yes	Yes	No	By key
Stores	Elements	Elements	Unique elements	Key-value pairs'''

#18. Practical Real-World Examples
#Example 1: Remove duplicate numbers

numbers = [10, 20, 10, 30, 20, 40, 50]

unique_numbers = set(numbers)

print(unique_numbers)

#Example 2: Find common students
python_students = {"Rahul", "Amit", "Sujit", "Rohit"}

java_students = {"Amit", "Sujit", "Vikas"}

common = python_students & java_students

print(common)

#Example 3: Find students enrolled in either course
python_students = {"Rahul", "Amit", "Sujit"}

java_students = {"Amit", "Vikas", "Rohit"}

all_students = python_students | java_students

print(all_students)

#Example 4: Find students enrolled only in Python
python_students = {"Rahul", "Amit", "Sujit"}

java_students = {"Amit", "Vikas", "Rohit"}

only_python = python_students - java_students

print(only_python)

#Example 5: Find unique characters in a string
word = "programming"

unique_chars = set(word)

print(unique_chars)
print(len(unique_chars))

'''19. Important Python Set Methods – Quick Revision
Method	Purpose
add()	Add one element
update()	Add multiple elements
remove()	Remove an element (raises error if absent)
discard()	Remove an element safely
pop()	Remove arbitrary element
clear()	Remove all elements
copy()	Copy a set
union()	Combine sets
intersection()	Find common elements
difference()	Find elements in first set only
symmetric_difference()	Find non-common elements
issubset()	Check subset
issuperset()	Check superset
isdisjoint()	Check no common elements
intersection_update()	Update set with common elements
difference_update()	Remove elements found in another set
symmetric_difference_update()	Update with non-common elements'''

'''21. Mini Project: Remove Duplicate Values from a List
Let's create a small Python project using sets.'''
numbers = [10, 20, 30, 10, 40, 20, 50, 30]

print("Original List:", numbers)

unique_numbers = set(numbers)

print("After Removing Duplicates:", unique_numbers)

print("Total Unique Numbers:", len(unique_numbers))