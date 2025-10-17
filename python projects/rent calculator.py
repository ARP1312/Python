rent = int(input("Enter your hostel rent = "))
food = int(input("Enter the amount of food ordered = "))
electricity_bill = int(input("Enter the total of electricity spend = "))
charge_per_unit = int(input("Enter the charge per unit = "))
peoples = int(input("Enter the no persons living in the room = "))



total_bill = electricity_bill * charge_per_unit

result = (rent + food + total_bill) // peoples

print("-----------------------------------------")
print("Each person should pay = ",result)

