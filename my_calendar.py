import calendar

year=int(input("Enter Year:"))

print("1.View full Calendar")
print("2.View specific Month Calendar")
print("3.Exit")

choice=int(input("Enter your Choice:"))

if choice ==1:
    print(calendar.calendar(year))

elif choice==2:
    month =int(input("Enter Month(1-12):"))
    print(calendar.month(year,month))

elif choice==3:
    print("Thank You!")
else:
    print("Invalid Choice,Please enter(1-12)")