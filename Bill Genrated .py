units = float(input("Enter electricity unit consumed:"))

bill= 0

if units <= 100:
    bil = units * 5
elif units <= 200:
    bill = (100 * 5) + (units - 100) * 7
else:
    bill = (100 * 5) + (100 * 7) + (units - 200) * 10

fixed_charge = 150
total_bill = bill + fixed_charge

print("\n----- Electricity Bill-----")
print(f"Units Consumed: {units}")
print(f"Energy Charge:  {bill:.2f}")
print(f"Fixed Charge: {fixed_charge}")
print(f"Total Bill: {total_bill:.2f}")


