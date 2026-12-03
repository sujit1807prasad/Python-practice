#Conditional statements in Python are used to make decisions in a program.

#They allow a program to execute different blocks of code depending on whether a condition is True or False.

#In simple words:

#Conditional statements help Python decide what to do in different situations.

#For example:
#- If a student gets 40 or more marks, they pass.
#- If the temperature is high, display "It's hot".
#- If a person is 18 or older, they can vote.
#- If a number is positive, display "Positive number".

#1. Types of Conditional Statements in Python
#Python mainly has four types of conditional statements:
#1. if statement
#2. if-else statement
#3. if-elif-else statement
#4. Nested if statement
#Conditional statements structure

#What is an if Statement?
#The if statement executes a block of code only when a given condition is True.
#Syntax:
#if condition:
    #statement

from numbers import Real


age = 20

if age >= 18:
    print("You are eligible")

#Explanation:
#- age = 20: Stores the age.
#- if age >= 18: Checks whether age is greater than or equal to 18.
#- The condition is True.
#- Therefore, Python executes print().

#Another example:
number = 10

if number > 0:
    print("Positive number")

#Important: If the condition is False, the code inside the if block will not execute.

#What is an if-else Statement?
#The if-else statement is used when we have two possible conditions or choices.
#- If the condition is True, the if block executes.
#- If the condition is False, the else block executes.

#Syntax:
#if condition:
    #statement1
#else:
    #statement2

age = 16

if age >= 18:
    print("Adult")
else:
    print("Minor")

#Explanation:
#Here, age is 16.
#The condition age >= 18 is False, so Python executes the else block.

#Another example: Check whether a number is even or odd.
number = 7

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")

#How does it work?
#- % is the modulus operator.
#- It returns the remainder after division.
#- Even numbers have remainder 0 when divided by 2.
#- Odd numbers have remainder 1.

#What is an if-elif-else Statement?
#The if-elif-else statement is used when we need to check multiple conditions.

#Here:
#- if checks the first condition.
#- elif checks another condition if the previous condition is False.
#- else executes when all conditions are False.

#Syntax:
#if condition1:
 #   statement1
#elif condition2:
 #   statement2
#elif condition3:
 #   statement3
#else:
 #   statement4

 #Example: Find grades based on marks.
    marks = 85

if marks >= 90:
    print("Grade A+")

elif marks >= 80:
    print("Grade A")

elif marks >= 70:
    print("Grade B")

elif marks >= 60:
    print("Grade C")

else:
    print("Fail")

#Explanation:
#Python checks conditions from top to bottom.
#1. Is marks greater than or equal to 90? False.
#2. Is marks greater than or equal to 80? True.
#3. Python prints Grade A.
#4. The remaining conditions are skipped.
#Important: Python executes only the first matching block in an if-elif-else chain.

#What is a Nested if Statement?
#A nested if statement means writing an if statement inside another if statement.
#It is useful when a second condition should be checked only after the first condition is True.
#Syntax:
#if condition1:
 #   if condition2:
  #      statement

age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID required")
else:
    print("Entry not allowed")

#Explanation:
#1. First, Python checks whether age is at least 18.
#2. The condition is True.
#3. Then it checks whether the person has an ID.
#4. Both conditions are True, so entry is allowed.
#Nested conditions are useful for checking multiple dependent requirements.

#Comparison Operators Used in Conditional Statements
#Comparison operators compare two values and return either True or False.
#Operator	|Meaning|	Example
#==	|Equal to	5 == 5 → True
#!=	|Not equal to	5 != 3 → True
#>	|Greater than	10 > 5 → True
#<	|Less than	3 < 8 → True
#>=	|Greater than or equal to	5 >= 5 → True
#<=	|Less than or equal to	4 <= 6 → True

#Example:
a = 10
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

#Logical Operators in Conditional Statements
#Logical operators are used to combine multiple conditions.

#Python has three main logical operators:
#Operator|	Meaning
#and	|Both conditions must be True
#or	|At least one condition must be True
#not|	Reverses the result

#A. AND operator
#Both conditions must be True.
age = 20
marks = 80

if age >= 18 and marks >= 60:
    print("Both conditions are satisfied")
else:
    print("Conditions are not satisfied")

#B. OR operator
#At least one condition must be True.
day = "Sunday"

if day == "Saturday" or day == "Sunday":
    print("It's a holiday")
else:
    print("It's a working day")

#C. NOT operator
#The not operator reverses True into False and False into True.
is_raining = False

if not is_raining:
    print("You can go outside")
else:
    print("Stay inside")

#8. The pass Statement
#The pass statement does nothing. It is used as a placeholder when you want to write a condition but haven't decided what code to put inside it yet.
#Example:
age = 20

if age >= 18:
    pass
else:
    print("Not eligible")
#No output is displayed because the if condition is True and its block contains only pass.

#The Short-Hand If Statement
#Python allows you to write a simple if statement in one line.
#Example:
age = 20
if age >= 18: print("Eligible to vote")

#The Short-Hand If-Else Statement
#Python also allows you to write an if-else statement in one line.
age = 20
print("Eligible to vote") if age >= 18 else print("Not eligible")

#11. Membership Operators in Conditions
#Membership operators check whether a value exists inside a sequence such as a list, tuple, or string.

#Two membership operators:
#- in
#- not in
fruits = ["apple", "banana", "mango"]

if "apple" in fruits:
    print("Apple is available")
else:
    print("Apple is not available")

#Another example:
name = "Alice"
if "b" not in name:
    print("Character not found")

#Identity Operators in Conditions
#Identity operators check whether two variables refer to the same object.
#- is
#- is not
#Example:
a = None

if a is None:
    print("Value is empty")
else:
    print("Value is available")

#Remember: == checks value equality, while is checks object identity.

#Indentation in Conditional Statements
#Indentation means spaces at the beginning of a line.
#Python uses indentation to identify which statements belong to a conditional block.
#Correct example:
age = 20

if age >= 18:
    print("Eligible")
    print("Welcome")
#Incorrect example:
age = 20    
if age >= 18:
 print("Eligible")
#This produces an IndentationError.
#Important: Use four spaces for each indentation level. Consistent indentation is essential in Python.


#13. Real-Life Examples of Conditional Statements
#Example 1: Checking if a number is positive, negative, or zero.
number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")

elif number < 0:
    print("Negative number")

else:
    print("Zero")

#Example 2: Checking if a person is eligible to vote based on age.
age = int(input("Enter your age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

#Example 3: Checking if a student passed or failed based on marks.
marks = int(input("Enter your marks: "))
if marks >= 50:
    print("Student has passed")
else:
    print("Student has failed")

#Example 4: Find the Largest of Three Numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

if num1 >= num2 and num1 >= num3:
    print("num1 is the largest")
elif num2 >= num1 and num2 >= num3:
    print("num2 is the largest")
else:
    print("num3 is the largest")

#Example 5: Simple Calculator using Conditional Statements
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "*":
    print(num1 * num2)
elif operator == "/":
    print(num1 / num2)
else:
  print("Invalid Choice")

#Example 6: Check if a year is a leap year
year = 2026

if year % 400 == 0:
    print("Leap year")

elif year % 100 == 0:
    print("Not a leap year")

elif year % 4 == 0:
    print("Leap year")

else:
    print("Not a leap year")

#Important Difference Between Conditional Statements
#Statement|	Purpose
#if	Checks| one condition
#if-else	|Chooses between two possibilities
#if-elif-else|	Checks multiple conditions
#Nested if	|Checks conditions inside other conditions
#Ternary	|Writes a simple if-else in one line

