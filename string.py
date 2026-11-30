#A string in Python is a sequence of characters used to store text. It can contain letters, numbers, symbols, spaces and even emojis.

#Strings are one of the most important topics in Python, especially for beginners.

#1. What is a String?
#A string is a collection of characters enclosed within quotation marks.
name = "Sujit"
city = 'Bhubaneswar'
print(name)
print(city)

#Here:
#- name stores the string "Sujit".
#- city stores the string "Bhubaneswar".
#Python supports three main ways to write strings:
a = "Hello"
b = 'Hello'
c = """Hello"""



#All three are valid strings in Python.
#2. Creating Strings
#Using double quotation marks
name = "Python"
print(name)

#Using single quotation marks
name = 'Python'
print(name)

#Using triple quotation marks
#Triple quotes are useful for writing multiple lines of text.
message = """Hello,
Welcome to Python
Programming."""
print(message)

#When to use which quotation mark?
#Quotation	Example	Use
#Single	'Hello'	Normal strings
#Double	"Hello"	Normal strings
#Triple	"""Hello"""	Multiline strings

#3. Strings with Quotes Inside
#You can put quotation marks inside a string by choosing the other type of quotation mark.
message="Python is 'easy'"
print(message)

#Another example:
message = 'He said "Hello"'
print(message)

#Using escape characters
message = "He said \"Hello\""
print(message)

#4. String Indexing
#Indexing means accessing individual characters of a string using their position.
#Python indexing starts from 0, not 1.

#word = "Python"
#Character	P	y	t	h	o	n
#Positive index	0	1	2	3	4	5
#Negative index	-6	-5	-4	-3	-2	-1

#Positive indexing
word = "Python"

print(word[0])
print(word[1])
print(word[2])

#Negative indexing
#Negative indexing starts from the end of the string.

word = "Python"

print(word[-1])
print(word[-2])
print(word[-3])

#Indexing practice
name = "Programming"

print(name[0])
print(name[3])
print(name[-1])
print(name[-4])
#Remember: accessing a character outside the string's index range causes an IndexError.

#5. String Slicing
#Slicing means extracting a part of a string.

#Syntax:
#string[start:end:step]
#Parameter	Meaning
#start	Starting index
#end	Ending index (excluded)
#step	How many positions to move

#Basic slicing
word="Python"
print(word[0:3])

#Examples of slicing
word = "Python"

print(word[0:2])   # Py
print(word[2:5])   # tho
print(word[1:4])   # yth
print(word[:4])    # Pyth
print(word[2:])    # thon
print(word[:])     # Python

#Slicing with step
word="Python"
print(word[::2])
#It takes every second character

#Reverse a string using slicing
word="Python"
print(word[::-1])

#More slicing examples
text = "Programming"

print(text[0:10:2])
print(text[1:8:2])
print(text[::-1])
print(text[-5:])
print(text[:-3])

#6. Strings are Immutable
#Immutable means a string cannot be changed directly after it is created.
#name="Python"
#name[0]="J"
#this causes a TypeError.
#You cannot directly change an individual character.

#How to change a string indirectly
name = "Python"

name = "J" + name[1:]

print(name)
#Here, a new string is created rather than changing the old string.

#7. String Operators
#Python provides several operators for working with strings.

#A. Concatenation (+)
#Concatenation means joining two or more strings.
first = "Hello"
second = "World"

result = first + " " + second

print(result)

#B. Repetition (*)
#The repetition operator repeats a string.
text = "Python "

print(text * 3)

#C. Membership operators (in, not in)
#These operators check whether a particular substring exists in another string.
text = "Python Programming"

print("Python" in text)
print("Java" in text)
print("Java" not in text)

#D. Comparison operators
#Strings can be compared with operators such as ==, !=, >, <, >= and <=.
a = "Python"
b = "Python"
c = "Java"

print(a == b)
print(a != c)

#String comparisons are case-sensitive and generally use Unicode character values in lexicographical order.

print("apple" == "Apple")  # False
print("abc" < "abd")       # True

#8. Important String Methods in Python
#Python has many built-in string methods that help you manipulate text.

#String methods do not modify the original string because strings are immutable.
#A. upper() — Convert to uppercase
text="python"
print(text.upper())

#B. lower() — Convert to lowercase
text="PYTHON"
print(text.lower())

#C. capitalize() — Capitalize the first character
text="Python programming"
print(text.capitalize())

#D. title() — Capitalize each word
text="python programming language"
print(text.title())

#E. swapcase() — Swap uppercase and lowercase
text = "PyThOn"

print(text.swapcase())

#F. casefold() — Stronger case normalization
text = "PYTHON"

print(text.casefold())

#9. Removing Spaces from Strings
#strip() — Remove spaces from both ends
text = "   Python   "

print(text.strip())

#lstrip() — Remove spaces from the left
text = "   Python"

print(text.lstrip())

#rstrip() — Remove spaces from the right
text="python  "

print(text.rstrip())
#These methods remove whitespace from the ends, not from the middle.

#10. Replacing Strings
#replace()
#This method replaces a particular substring with another substring.

#Syntax:
#string.replace(old, new, count)

#- old = text you want to replace.
#- new = replacement text.
#- count = optional maximum number of replacements.
#Example:
text = "I love Java"

result = text.replace("Java", "Python")

print(result)
#Example with count:
text = "apple apple apple"

print(text.replace("apple", "orange", 2))

#11. Searching in Strings
#A. find()
#Returns the index of the first occurrence of a substring, or -1 if it is not found.
text = "Python Programming"

print(text.find("Pro"))
print(text.find("Java"))

#B.index()
#Returns the index of the first occurrence, but raises a ValueError if the substring is not found.
text="Python"
print(text.index("t"))

#C. count()
#Counts how many times a substring occurs
text = "banana"

print(text.count("a"))

#D. startswith()
#Checks whether the string begins with a particular substring.
text = "Python Programming"

print(text.startswith("Python"))

#E. endswith()
#Checks whether the string ends with a particular substring.
text = "Python Programming"

print(text.endswith("Programming"))

#12. Splitting and Joining Strings
#A. split()
#The split() method converts a string into a list.
text = "Python is easy"

result = text.split()

print(result)
#Splitting using a separator
text = "apple,banana,mango"

result = text.split(",")

print(result)

#B. join()
#The join() method joins multiple strings into a single string.

words = ["Python", "is", "easy"]

result = " ".join(words)

print(result)
#Join using a hyphen
words = ["2026", "11", "29"]

result = "-".join(words)

print(result)

#Difference between split() and join()
#split() |	join()
#Converts a string into a list	|Converts an iterable of strings into one string
#Separates text |	Combines text
#"a b".split() |	" ".join(["a", "b"])

#13. Checking String Characters
#Python provides several methods to check whether a string contains particular types of characters.
#Method	Meaning	Example
#isalpha() |	Only letters	|"abc".isalpha()
#isdigit()|	Digit characters	|"123".isdigit()
#isnumeric()|	Numeric characters|	"123".isnumeric()
#isalnum()|	Letters or digits|	"abc123".isalnum()
#isspace()|	Whitespace characters |" ".isspace()
#islower()|	Lowercase characters	|"abc".islower()
#isupper()|	Uppercase characters	|"ABC".isupper()
#istitle()|	Title-cased words	|"Hello World".istitle()
#Example;
text = "Python123"

print(text.isalpha())
print(text.isdigit())
print(text.isalnum())
#Another Example;
print("123".isdigit())       # True
print("abc".isalpha())       # True
print("abc123".isalnum())    # True
print("   ".isspace())       # True

#18. String Formatting
#String formatting allows you to insert variables and values into text.

#There are three important methods.
#A. Using f-strings (Recommended)
name = "Rahul"
age = 20

print(f"My name is {name} and my age is {age}")

#Why use f-strings?
#- Easy to read
#- Easy to write
#- Supports calculations inside {}

#Calculation inside f-string
a = 10
b = 20

print(f"Sum = {a + b}")

#B. Using format() method
name = "Rahul"
age = 20
print("My name is {} and my age is {}".format(name, age))

#C. Using % formatting
name = "Rahul"
age = 20
print("My name is %s and my age is %d" % (name, age))

#Symbol	Meaning
#%s	String
#%d	Integer
#%f	Floating-point number
#Modern Python tip: Prefer f-strings for most everyday formatting.

#9. Escape Characters
#Escape characters are special characters written using a backslash (\).
#Escape	Meaning
#\n	New line
#\t	Tab
#\\	Backslash
#\'	Single quote
#\"	Double quote

#A. New line — \n
print("Hello\nWorld")

#B. Tab — \t
print("Hello\tWorld")

#C. Backslash — \\
print("This is a backslash: \\")

#D. Single quote — \'
print('It\'s a beautiful day')

#E. Double quote — \"
print("He said \"Hello\"")

#20. Raw Strings
#A raw string treats backslashes mostly as literal characters instead of escape sequences.

#We use r before the quotation mark.
text = r"C:\Users\Student\Python"

print(text)
#Raw strings are useful when working with Windows paths and regular expressions.

#Note: Raw strings still have limitations; for example, a raw string cannot end with an odd number of backslashes.

#22. Looping Through Strings
#You can use loops to access each character in a string.
#A. Using for loop
text = "Python"
for char in text:
    print(char)

#B. Using while loop
text = "Python"
i = 0
while i < len(text):
    print(text[i])
    i += 1

#C.Using enumerate()
#enumerate() gives you both the index and the character.
text = "Python"

for index, character in enumerate(text):
    print(index, character)

#Length() of a string
text="Hello"
print(len(text))

#Example with spaces
text = "Hello World"
print(len(text))



#F.. Aligning text
name = "Python"

print(f"{name:<10}")
print(f"{name:>10}")
print(f"{name:^10}")

#Format|	Meaning
#<	Left| alignment
#>	Right| alignment
#^	Center| alignment
#"""24. String Method Cheat Sheet
#Frequently used string methods for beginners and programmers
#Method	Purpose	Example
#upper()	Uppercase	"abc".upper()
#lower()	Lowercase	"ABC".lower()
#capitalize()	Capitalize first character	"hello".capitalize()
#title()	Capitalize words	"hello world".title()
#swapcase()	Swap case	"PyThOn".swapcase()
#casefold()	Case-insensitive comparison preparation	"ABC".casefold()
#strip()	Remove whitespace from both ends	" hi ".strip()
#lstrip()	Remove whitespace from left	" hi".lstrip()
#rstrip()	Remove whitespace from right	"hi ".rstrip()
#replace()	Replace text	"hi".replace("i","o")
#find()	Find substring or -1	"python".find("t")
#index()	Find substring or raise error	"python".index("t")
#count()	Count substring	"banana".count("a")
#split()	Split into list	"a b".split()
#join()	Join strings	" ".join(["a","b"])
#startswith()	Check beginning	"Python".startswith("Py")
#endswith()	Check ending	"Python".endswith("on")
#isalpha()	Check letters	"abc".isalpha()
#isdigit()	Check digits	"123".isdigit()
#isalnum()	Check letters/digits	"abc123".isalnum()
#isspace()	Check whitespace	" ".isspace()
#islower()	Check lowercase	"abc".islower()."""

#Program 1: Reverse a string
text = input("Enter a string: ")

reverse = text[::-1]

print("Reverse =", reverse)

#Program 2: Check palindrome
#A palindrome is a word that reads the same forward and backward, such as madam.
text = input("Enter a word: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

#Program 3: Count vowels
text = input("Enter a string: ")

count = 0

for ch in text.lower():
    if ch in "aeiou":
        count += 1

print("Vowels =", count)

#Program 4: Count consonants
text = input("Enter a string: ")

count = 0

for ch in text.lower():
    if ch.isalpha() and ch not in "aeiou":
        count += 1

print("Consonants =", count)

#Program 5: Count digits
text = input("Enter a string: ")

count = 0

for ch in text:
    if ch.isdigit():
        count += 1

print("Digits =", count)

#Program 6: Count uppercase and lowercase
text = input("Enter a string: ")

upper = 0
lower = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print("Uppercase =", upper)
print("Lowercase =", lower)

#Program 7: Count words
text = input("Enter a sentence: ")

words = text.split()

print("Total words =", len(words))

#Program 8: Remove spaces
text = input("Enter a string: ")

result = text.replace(" ", "")

print("Without spaces =", result)

#Program 9: Count frequency of a character
text = input("Enter a string: ")
ch = input("Enter a character: ")

count = text.count(ch)

print("Frequency =", count)

#Program 10: Remove duplicate characters
text = input("Enter a string: ")

result = ""

for ch in text:
    if ch not in result:
        result += ch

print("Result =", result)

#Program 11: Find the largest word
text = input("Enter a sentence: ")

words = text.split()

largest = max(words, key=len)

print("Largest word =", largest)
print("Length =", len(largest))

#Program 12: Count each character's frequency
text = input("Enter a string: ")

for ch in text:
    if ch not in text[:text.index(ch)]:
        print(ch, "=", text.count(ch))

#Note: The above version works for basic examples but has limitations when duplicate-character positions and efficiency matter. A better general version is:
text = input("Enter a string: ")

frequency = {}

for ch in text:
    frequency[ch] = frequency.get(ch, 0) + 1

for ch, count in frequency.items():
    print(ch, "=", count)

#Program 13: Check whether two strings are anagrams
#Anagrams are words that contain the same letters in a different order, such as listen and silent.
a = input("Enter first word: ")
b = input("Enter second word: ")

if sorted(a.lower()) == sorted(b.lower()):
    print("Anagram")
else:
    print("Not Anagram")

#Program 14: Reverse each word in a sentence
text = input("Enter a sentence: ")

words = text.split()

result = []

for word in words:
    result.append(word[::-1])

print(" ".join(result))

#Program 15: Find the first non-repeating character
text = input("Enter a string: ")

for ch in text:
    if text.count(ch) == 1:
        print("First non-repeating character =", ch)
        break
else:
    print("No non-repeating character")