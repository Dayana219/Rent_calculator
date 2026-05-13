##Input we need from the user
## Total Rent
# Total food ordered for snacks
#electricity bill
# charge per unit
#person living in the house



##output
#toral amount to be paid by each person

rent = int(input("Enter the total rent: "))
food = int(input("Enter the total food ordered for snacks: ")) 
electricity_bill = int(input("Enter the electricity bill: "))
charge_per_unit = int(input("Enter the charge per unit: "))

total_electricity_charge = electricity_bill * charge_per_unit

output = rent + food + total_electricity_charge

print("Total amount to be paid by each person: ", output)
