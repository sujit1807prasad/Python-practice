#Arithmetic Operators
#'''Used to perform mathematical calculations.
#Operator Meaning Example#
#+ Addition 10 + 5#
#- Subtraction 10 - 5#
#* Multiplication 10 * 5#
#/ Division 10 / 5#
#% Modulus (remainder) 10 % 3#
#// Floor division 10 // 3#
#** Exponentiation 2 ** 3'''#

a = 10
b = 3

print(a + b)
print(a % b)
print(a // b)
print(a ** b)


#Comparison (Relational) Operators
#Used to compare two values. The result is always True or False.
#Operator Meaning Example Result
#== Equal to 10 == 10 True
#!= Not equal 10 != 5 True
#> Greater than 10 > 5 True
#< Less than 10 < 5 False
#>= Greater or equal 10 >= 10 True
#<= Less or equal 5 <= 10 True

a = 20
b = 10

print(a > b)
print(a == b)
print(a != b)


#Assignment Operators
#Used to assign values to variables or update their values.
#Operator Example Same as
#= x = 10 Assign 10
#+= x += 5 x = x + 5
#-= x -= 5 x = x - 5
#*= x *= 5 x = x * 5
#/= x /= 5 x = x / 5
#%= x %= 3 x = x % 3
#//= x //= 3 x = x // 3
#**= x **= 2 x = x ** 2

x = 10
x += 5

print(x)



#Logical Operators
#Used to combine multiple conditions.
#Python has three logical operators:
#Operator Meaning
#and True if both conditions are true
#or True if at least one condition is true
#not Reverses the result
#Example:

a = 10
b = 20

print(a > 5 and b > 15)
print(a > 15 or b > 15)
print(not(a > 5))


#Bitwise Operators
#Used to perform operations on binary numbers (bits).
#Operator Meaning
#& AND
#\| OR
#^ XOR
#~ NOT
#<< Left shift
#>> Right shift
#Example:


a = 5
b = 3

print(a & b)
print(a | b)
print(a ^ b)

#Explanation:
#5 = 0101
#3 = 0011
#AND = 0001 (1)


#Membership Operators
#Used to check whether a value exists in a sequence such as a list, tuple or string.
#Operator Meaning
#in Checks whether a value exists
#not in Checks whether a value does not exist
#Example:

fruits = ["Apple", "Mango", "Banana"]

print("Mango" in fruits)
print("Orange" not in fruits)


#Identity Operators
#Used to check whether two variables refer to the same object in memory.
#Operator Meaning
#is Checks whether both refer to the same object
#is not Checks whether they refer to different objects

a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)
print(a is c)
print(a == c)

#Remember:
#== compares values.
#is compares object identity
