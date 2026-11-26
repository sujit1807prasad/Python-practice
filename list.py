#Starting the code via lists

fruits = ["Apple", "Mango", "Banana", "Orange"]#Starting the list

print(fruits)

numbers = [10, 20, 30, 40, 50]#list of numbers

print(numbers)

names = ["Rahul", "Amit", "Rohit"]#list of strings

print(names)

data = [10, "Python", 20.5, True]#mixed data types

print(data)

my_list = []#Empty list

print(my_list)

fruits = ["Apple", "Mango", "Banana", "Orange"]#List indexing

print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits[3])

fruits = ["Apple", "Mango", "Banana", "Orange"]#Negative indexing

print(fruits[-1])
print(fruits[-2])
print(fruits[-3])

numbers = [10, 20, 30, 40, 50]#List slicing

print(numbers[1:4])

numbers = [10, 20, 30, 40, 50]#More slicing examples

print(numbers[:3])
print(numbers[2:])
print(numbers[::2])
print(numbers[::-1])

fruits = ["Apple", "Mango", "Banana"]#Changing list items

fruits[1] = "Orange"

print(fruits)

fruits = ["Apple", "Mango"]#Adding elements to a list (Append)

fruits.append("Banana")

print(fruits)


fruits = ["Apple", "Mango", "Banana"]#Insert() elements

fruits.insert(1, "Orange")

print(fruits)

a = [10, 20, 30]#Entend() elements
b = [40, 50]

a.extend(b)

print(a)

#Removing elements from the list

numbers = [10, 20, 30, 40]#remove()

numbers.remove(20)

print(numbers)

numbers = [10, 20, 30, 40]#pop()

numbers.pop(1)

print(numbers)

numbers = [10, 20, 30]#If we do not provide an index, pop() removes the last element.

numbers.pop()

print(numbers)


numbers = [10, 20, 30, 40]#del

del numbers[1]

print(numbers)

numbers = [10, 20, 30]#clear()

numbers.clear()

print(numbers)

fruits = ["Apple", "Mango", "Banana"]#index()Returns the index of a specified element.

print(fruits.index("Mango"))

numbers = [10, 20, 10, 30, 10]#count() Counts how many times an element appears.Counts how many times an element appears.

print(numbers.count(10))

numbers = [50, 10, 40, 20, 30]#sort()

numbers.sort()

print(numbers)

numbers = [50, 10, 40, 20, 30]#for descending order

numbers.sort(reverse=True)

print(numbers)


numbers = [10, 20, 30, 40]#reverse()

numbers.reverse()

print(numbers)

a = [10, 20, 30]#copy()

b = a.copy()

print(b)


#Finding the Length of a List
#Python provides the len() function to count the number of elements in a list.

#Example:
fruits = ["Apple", "Mango", "Banana", "Orange"]#len()

print(len(fruits))

#Checking Whether an Element Exists in a List
#We can use the in and not in operators to check whether an element exists.

fruits = ["Apple", "Mango", "Banana"]#in not in

print("Mango" in fruits)
print("Orange" not in fruits)

#Looping through list
numbers = [10, 20, 30, 40]#using for loop

for x in numbers:
    print(x)

numbers = [10, 20, 30, 40]#Using while loop

i = 0

while i < len(numbers):
    print(numbers[i])
    i = i + 1

#List Operations
#Python supports several operations on lists.

a = [10, 20]#Concatenation(+)
b = [30, 40]

c = a + b

print(c)



a = [10, 20]#Repetition(*)

print(a * 3)


a = [10, 20, 30]#Membership(t/f)

print(20 in a)


#Nested Lists in Python
#A list inside another list is called a nested list.

students = [     #NL
    ["Rahul", 20],
    ["Amit", 21],
    ["Rohit", 19]
]

print(students)


students = [  #Accessing nested list elements:
    ["Rahul", 20],
    ["Amit", 21]
]

print(students[0][0])
print(students[0][1])


#List Comprehension
#List comprehension is a shorter way of creating a new list from an iterable.

#SYNTAX   new_list = [expression for item in iterable]

numbers = [1, 2, 3, 4, 5]#Squares

squares = [x*x for x in numbers]

print(squares)

numbers = [1, 2, 3, 4, 5, 6]#List comprehension with a condition

even = [x for x in numbers if x % 2 == 0]

print(even)

#Important program via list topic


numbers = [10, 50, 20, 80, 30]#the max and min number

print("Maximum =", max(numbers))
print("Minimum =", min(numbers))


numbers = [10, 20, 30, 40, 50]#Sum of lists

total = sum(numbers)

print("Sum =", total)


numbers = [10, 20, 30, 40, 50]#Cal the average of list elements

total = sum(numbers)
average = total / len(numbers)

print("Average =", average)


numbers = [10, 20, 30, 40, 50]#Search an element in a list

search = int(input("Enter number: "))

if search in numbers:
    print("Element found")
else:
    print("Element not found")



numbers = [10, 20, 10, 30, 10, 40]#Count the occurence of an element

count = numbers.count(10)

print("10 occurs", count, "times")


numbers = [10, 15, 20, 25, 30, 35]#Find Even and Odd numbers in a list

for i in numbers:
    if i % 2 == 0:
        print(i, "is Even")
    else:
        print(i, "is Odd")



numbers = [10, 15, 20, 25, 30, 35]#Separate even and odd numbers

even = []
odd = []

for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even numbers:", even)
print("Odd numbers:", odd)


numbers = [10, 20, 10, 30, 20, 40]#Remove duplicate elements

unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)

print(unique)




numbers = [10, 50, 20, 80, 30]#The Second largest number

numbers.sort()

print("Second largest =", numbers[-2])



numbers = [10, 20, 30, 40]#Copy one list into another

new_list = numbers.copy()

print("Original list:", numbers)
print("Copied list:", new_list)



list1 = [10, 20, 30]#Merge two lists
list2 = [40, 50, 60]

result = list1 + list2

print(result)


list1 = [10, 20, 30, 40]#The common element in two lists
list2 = [30, 40, 50, 60]

for i in list1:
    if i in list2:
        print(i)



numbers = [3, 4, 5]#Factorial of each number in a list

for num in numbers:
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    print("Factorial of", num, "=", fact)




numbers = [10, 50, 20, 80, 30]#The largest number without using max()

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Largest number =", largest)



numbers = [10, -5, 0, 20, -10, 0, 30]#Separate positive,negative and zero numbers

positive = []
negative = []
zero = []

for i in numbers:
    if i > 0:
        positive.append(i)
    elif i < 0:
        negative.append(i)
    else:
        zero.append(i)

print("Positive:", positive)
print("Negative:", negative)
print("Zero:", zero)


words = ["Python", "Programming", "Java", "Computer"]#The longest word in a list

longest = words[0]

for word in words:
    if len(word) > len(longest):
        longest = word

print("Longest word:", longest)




matrix = [ #The transpose of a matrix
    [1, 2, 3],
    [4, 5, 6]
]

transpose = []

for i in range(3):
    row = []

    for j in range(2):
        row.append(matrix[j][i])

    transpose.append(row)

print(transpose)



A = [  #Add two matrix
    [1, 2],
    [3, 4]
]

B = [
    [5, 6],
    [7, 8]
]

result = []

for i in range(2):
    row = []

    for j in range(2):
        row.append(A[i][j] + B[i][j])

    result.append(row)

print(result)



numbers = [1, 2, 4, 6, 7, 9]#Missing numbers from a sequence

missing = []

for i in range(1, 10):
    if i not in numbers:
        missing.append(i)

print("Missing numbers:", missing)



numbers = [0, 10, 0, 20, 30, 0, 40]#Moves all zeros to the end

result = []

for i in numbers:
    if i != 0:
        result.append(i)

zeros = numbers.count(0)

result.extend([0] * zeros)

print(result)


numbers = [2, 4, 6, 8, 10, 12]#Pairs whose sum equals a target

target = 14

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(numbers[i], numbers[j])






numbers = [10, 20, 10, 30, 20, 10, 40]#The Frequency of every element

for i in numbers:
    if numbers.index(i) == numbers.index(i):
        if i not in []:
            pass

frequency = {}

for i in numbers:
    frequency[i] = frequency.get(i, 0) + 1

print(frequency)






