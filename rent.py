## Inputs we need from the user
# Total rent
# Total food ordered for snacking
#Electricity units spend
# Charge per unit
#Persons living in the flat/hostel


## Outputs we need to display
# Total amount you've to pay is

rent = int(input("Enter your hostel/flat rent: "))
food = int(input("Enter the amount of food ordered: "))
electricity_units = int(input("Enter the total of electricity units spent: "))
charge_per_unit = int(input("Enter the charge per unit of electricity: "))
persons = int(input("Enter the number of persons living in the flat/hostel: "))

total_bill=electricity_units*charge_per_unit

output = (rent + food + total_bill)/persons
print(f"Each person has to pay: {output}")

