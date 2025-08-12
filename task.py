print("Welcome to the Tip Calculator!")
total_bill = input("How much is the total bill? #")
tip_percent = input("How many percent of the total bill will you like to give as a tip?")
people_amt = input("How many people to split the bill?")
tip_amt = float(tip_percent)/100+1
# print(tip_amt)
bill_tip = float(total_bill) * tip_amt
# print(bill_tip)
bill_per_person = bill_tip / int(people_amt)
final_per_person = round(bill_per_person, 2)
print(f"Each person will pay: #{final_per_person}")

