'''1. What is a Loop in Python?
A loop is a programming structure that executes a block of code repeatedly as long as a given condition is satisfied or until all items in a sequence have been processed.

Simple example without a loop:'''
print("Hello Python")
print("Hello Python")
print("Hello Python")
print("Hello Python")
print("Hello Python")
#Now using a loop:
for i in range(5):
    print("Hello Python")
'''See the difference? We wrote only two lines to print the message five times.

That's the main purpose of loops.'''

'''2. Types of Loops in Python
Python has two main types of loops:
1>
For Loop

Used to iterate over a sequence or iterable, such as a list, tuple, string, or range.

2>
While Loop

Repeats a block of code as long as a condition remains true.

Other important loop concepts:
- Nested loops
- break statement
- continue statement
- pass statement
- range() function
- else with loops'''

'''3. For Loop in Python
What is a For Loop?
A for loop is used to iterate over a sequence of elements, such as:
- List
- Tuple
- String
- Set
- Dictionary
- Range
It executes the loop body once for each item.'''
#Syntax
#for variable in sequence:
    # statements
#Example 1: Print numbers from 1 to 5
for i in range(1,6):
  print(i)
'''Explanation:
- for starts the loop.
- i is the loop variable.
- range(1, 6) generates numbers from 1 to 5.
- print(i) displays each number.
- The loop stops after processing 5.'''
#Example 2: Print numbers from 1 to 10
for i in range(1,11):
   print(i)
#Example 3: Print even numbers
for i in range(2, 21, 2):
    print(i)
#Example 4: Print odd numbers
for i in range(1, 20, 2):
    print(i)

'''4. Understanding the range() Function
The range() function is very important when learning loops.

It generates a sequence of numbers.

There are three ways to use range().'''
#A.range(stop)
for i in range(5):
    print(i)
#It starts from 0 and stops before 5.
#B.range(start,stop)
for i in range(1, 6):
    print(i)
#It starts from 1 and stops before 6.
#C. range(start, stop, step)
for i in range(1, 11, 2):
    print(i)
'''Here:
- Start = 1
- Stop = 11 (excluded)
- Step = 2'''
'''Quick revision:
Syntax	Output
range(5)	0, 1, 2, 3, 4
range(1, 5)	1, 2, 3, 4
range(1, 10, 2)	1, 3, 5, 7, 9
range(10, 0, -1)	10 to 1'''

#D.range(start,stop,step)
for i in range(10,0,-1):
    print(i)

#5. For Loop with Strings
#A string is a sequence of characters. We can use a for loop to access each character.
#Example:
name = "Python"

for i in name:
    print(i)

#Explanation: Python takes each character from the string and prints it one by one.
#Example: Count characters in a string
name = "Python"

count = 0

for i in name:
    count += 1

print("Total characters:", count)

'''6. For Loop with Lists
A for loop can access every element of a list.'''
numbers = [10, 20, 30, 40, 50]

for num in numbers:
    print(num)
#Example:Calculate the sum of list elements
numbers = [10, 20, 30, 40, 50]

total = 0

for num in numbers:
    total += num

print("Total =", total)

#7. While Loop in Python
'''What is a While Loop?
A while loop executes a block of code repeatedly as long as the given condition is True.'''
#Syntax
#while condition:
    # statements
#Example 1: Print numbers from 1 to 5
i = 1

while i <= 5:
    print(i)
    i += 1
'''Explanation step by step:
1. i = 1 initializes the variable.
2. i <= 5 checks the condition.
3. If the condition is true, Python prints i.
4. i += 1 increases the value by 1.
5. The condition is checked again.
6. When i becomes 6, the condition becomes false and the loop stops.'''

'''How the while loop works
Start: i = 1


**Check: i True
Print i
i = i + 1
Check again

False
Stop loop'''
#Example 2: Print numbers from 10 to 1
i=10
while i>=1:
    print(i)
    i-=1
#Example 3: Print even numbers using while loop
i = 2

while i <= 20:
    print(i)
    i += 2
#Example 4: Sum of numbers from 1 to 10
i = 1
total = 0

while i <= 10:
    total += i
    i += 1

print("Sum =", total)
'''8. Difference Between For Loop and While Loop
For Loop	While Loop
Iterates over a sequence or iterable	Repeats while a condition is true
Commonly used when processing items	Commonly used when repetition depends on a condition
Often uses range()	Uses a condition
Loop variable advances through the iterable	Programmer usually updates the condition variable
Less risk of infinite loops	Can become infinite if the condition never becomes false

When should you use them?
- Use for when you know what sequence or collection you want to process.
- Use while when you want to repeat something until a condition changes.'''

'''9. Nested Loops in Python
What is a Nested Loop?
A nested loop means a loop inside another loop.

Python allows us to put a for loop inside another for loop, a while loop inside another while loop, or combine both types.'''
#Syntax:
#for i in sequence:
    #for j in sequence:
        # statements
#Example 1: Simple nested for loop
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
'''Explanation:
- Outer loop runs 3 times.
- Inner loop runs 3 times for every outer loop iteration.
- Total executions = 3 × 3 = 9.'''
#Example 2: Multiplication Table
num = 5

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
#Example 3: Print a Star Pattern
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()
'''Explanation:
- Outer loop controls the rows.
- Inner loop controls the number of stars.
- end=" " prints stars on the same line.
- print() moves to the next line.'''
#Example 4: Number Pattern
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

'''10. Break Statement in Python
What is Break?
The break statement is used to immediately terminate a loop, even if the loop condition is still true.'''
#Example:
for i in range(1, 11):

    if i == 5:
        break

    print(i)
'''Explanation:
- The loop starts from 1.
- When i becomes 5, the condition is true.
- break immediately stops the loop.
- Numbers after 5 are not printed.'''
#Example 2: Break in While Loop
i = 1

while i <= 10:

    if i == 6:
        break

    print(i)
    i += 1
'''11. Continue Statement in Python
What is Continue?
The continue statement skips the remaining statements in the current iteration and moves to the next iteration.'''
#Example:
for i in range(1, 6):

    if i == 3:
        continue

    print(i)
    '''Explanation:
- The loop starts from 1.
- When i becomes 3, continue skips print(i).
- The loop continues with 4.
- Therefore, 3 is not printed.'''

#Example 2: Print only odd numbers
for i in range(1, 11):

    if i % 2 == 0:
        continue

    print(i)

'''12. Pass Statement in Python
What is Pass?
The pass statement is a null statement. It does nothing when executed.

It is used when Python requires a statement syntactically, but you don't want to write the actual code yet.'''
#Example:
for i in range(1, 6):
    pass

print("Loop completed")

#Example 2:
for i in range(1, 6):

    if i == 3:
        pass

    print(i)
#Here, pass does not skip 3.It simply does noyhing.
'''13. Difference Between Break, Continue and Pass
This is a very important interview and examination question.
Statement	Meaning
break	Completely stops the loop
continue	Skips the current iteration
pass	Does nothing

Remember this simple example:'''
# break
for i in range(5):
    if i == 2:
        break
    print(i)

# continue
for i in range(5):
    if i == 2:
        continue
    print(i)

# pass
for i in range(5):
    if i == 2:
        pass
    print(i)

