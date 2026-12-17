#Match-Case Statement in Python
#The match-case statement in Python is a conditional statement used to compare a value with multiple possible patterns and execute the code for the matching pattern.
#It was introduced in Python 3.10.
#It is similar to the switch-case statement in languages like C, C++ and Java.
#A match-case statement is a control-flow statement in Python that checks a value against different patterns and executes the corresponding block of code.
#Syntax of match case
'''match expression:
    case pattern1:
        # code
    case pattern2:
        # code
    case pattern3:
        # code
    case _:
        # default code'''

#Explaination
#match: Starts the matching process.
#expression: The value we want to check.
#case: Defines a pattern to match.
#pattern: The value or pattern being compared.
#_: Default case, which matches anything if no earlier case matches.

#3. Simple Example of Match-Case
day = 2

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case _:
        print("Invalid day")
'''Explanation:
1. day = 2 stores the value 2.
2. Python checks the cases one by one.
3. case 1 does not match.
4. case 2 matches.
5. Python executes print("Tuesday").
'''
#4. Default Case Using Underscore (_)
#The underscore _ is used as a wildcard pattern.
#It works like the else block in an if-else statement when placed at the end.
#Example:
number = 10

match number:
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case _:
        print("Number not found")
#Here, none of the previous cases match, so the default case executes.

#5. Match-Case with Multiple Values
#You can match multiple values in one case using the | operator.
#Example:
day = 6

match day:
    case 1 | 2 | 3 | 4 | 5:
        print("Weekday")
    case 6 | 7:
        print("Weekend")
    case _:
        print("Invalid day")
'''Explanation:
- 1 | 2 | 3 | 4 | 5 matches any weekday number.
- 6 | 7 matches either Saturday or Sunday.
- | means OR in pattern matching.
'''

#6. Match-Case with Strings
#You can also use match-case to compare string values.
#Example:
fruit = "apple"

match fruit:
    case "apple":
        print("Apple is red or green")
    case "banana":
        print("Banana is yellow")
    case "mango":
        print("Mango is sweet")
    case _:
        print("Unknown fruit")

#7. Match-Case with User Input
#Example: Simple calculator.
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

match operator:
    case "+":
        print("Addition =", num1 + num2)

    case "-":
        print("Subtraction =", num1 - num2)

    case "*":
        print("Multiplication =", num1 * num2)

    case "/":
        if num2 != 0:
            print("Division =", num1 / num2)
        else:
            print("Cannot divide by zero")

    case _:
        print("Invalid operator")

#8. Match-Case with Conditions (Guards)
#Python also allows conditions inside a case using the if keyword. These are called guards.

#Example:
number = 15

match number:
    case n if n > 0:
        print("Positive number")

    case n if n < 0:
        print("Negative number")

    case 0:
        print("Zero")
'''Explanation:
- case n if n > 0: Matches a value and checks whether it is positive.
- case n if n < 0: Checks whether it is negative.
- case 0: Matches zero.
Here, n captures the value being matched.'''

#9. Match-Case with Lists
#Python supports sequence patterns that can match lists and tuples.
#Example:
numbers = [10, 20]

match numbers:
    case [10, 20]:
        print("Both numbers matched")

    case [10, 30]:
        print("Second number is 30")

    case _:
        print("No match found")
#Another Example using variable capture:
numbers = [10, 20, 30]

match numbers:
    case [a, b, c]:
        print("First:", a)
        print("Second:", b)
        print("Third:", c)

    case _:
        print("Different list")

#10. Match-Case with Dictionary
#Match-case also supports dictionary patterns.
student = {"name": "Rahul", "age": 20}

match student:
    case {"name": name, "age": age}:
        print("Name:", name)
        print("Age:", age)

    case _:
        print("Student information not found")
'''Here, Python checks whether the dictionary contains the required keys and captures their values.'''

'''11. Difference Between If-Else and Match-Case
If-Else	Match-Case
Uses if, elif, else	Uses match, case
Checks conditions	Matches values or patterns
Supports complex conditions	Supports structural pattern matching
Available in older Python versions	Introduced in Python 3.10
Uses else as default	Uses _ as wildcard'''
# Example using if-else:
number = 2

if number == 1:
    print("One")
elif number == 2:
    print("Two")
else:
    print("Other number")

#Same example using match-case:
number = 2

match number:
    case 1:
        print("One")
    case 2:
        print("Two")
    case _:
        print("Other number")
'''12. Important Rules of Match-Case
1. Match-case was introduced in Python 3.10.
2. The match statement must be followed by at least one case.
3. Indentation is compulsory.
4. The _ pattern is used as a wildcard.
5. The | operator matches multiple alternatives.
6. You can use if guards inside cases.
7. Python executes the first matching case.
8. There is no automatic fall-through between cases.
9. Match-case does not require a break statement.
10. Match-case can match complex structures like lists, tuples and dictionaries.'''


