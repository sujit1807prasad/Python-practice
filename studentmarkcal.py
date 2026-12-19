# Student Marks Calculator

subjects = []
marks = []

n = int(input("Enter number of subjects: "))

for i in range(n):
    sub = input(f"Enter subject {i+1} name: ")

    score = float(
        input(f"Enter marks for {sub} (out of 100): ")
    )

    subjects.append(sub)
    marks.append(score)

# Calculate total and percentage

total = sum(marks)
percentage = (total / (n * 100)) * 100

# Grade calculation

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

# Display result

print("\n------ Result ------")

for i in range(n):
    print(f"{subjects[i]} : {marks[i]}")

print(f"Total Marks : {total} / {n * 100}")
print(f"Percentage : {percentage:.2f}%")
print(f"Grade : {grade}")