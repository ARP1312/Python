print("1st Enter your hostel rent.")
print("2nd Enter the amount of food ordered.")
print("3rd Enter the total electricity units consumed.")
print("4th Enter the charge per unit.")
print("5th Enter the number of persons living in the room.")
print("============================================================")

print("Enter the amount and press the Enter key.")
rent = int(input("rent == "))

print("Enter the amount and press the Enter key.")
food = int(input("food == "))

print("Enter the amount and press the Enter key.")
electricity_bill = int(input("electricity == "))

print("Enter the amount and press the Enter key.")
charge_per_unit = int(input("charge per unit == "))

print("Enter the no and press Enter for result")
peoples = int(input("no of peoples == "))


total_bill = electricity_bill * charge_per_unit
result = (rent + food + total_bill) // peoples

print("-----------------------------------------")
print("Each person should pay =", result)
