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