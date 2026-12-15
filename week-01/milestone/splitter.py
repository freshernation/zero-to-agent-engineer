# Week 1 Milestone - Bill Splitter
# Author:
#
# Ask, in this order and with exactly this prompt text:
#     Bill total:
#     Number of people:
#     Service (good/ok/poor):
#
# Tip: good = 20%, ok = 15%, poor = 10%, anything else = treat as ok
#
# Print exactly three lines:
#     Tip (20%): $12.00
#     Total: $72.00
#     Each person pays: $18.00

bill_total = float(input("Bill total: "))     
people = int(input("Number of people: "))
service = input("Service (good/ok/poor): ").lower()

# Calculate tip 

if service == "good":
    tip_percentage = 0.20
elif service == "poor":
    tip_percentage = 0.10
else:
    tip_percentage = 0.15

# Calculate tip and total
tip = bill_total * tip_percentage
total = bill_total + tip

# Calculate amount per person
each_person = total / people

# Display results
print(f"Tip : ${tip:.2f}")
print(f"Total: ${total:.2f}")
print(f"Each person pays: ${each_person:.2f}")

