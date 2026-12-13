# Day 3, exercise 4
# Base $12.00 | under 13 -> $8.00 | 65+ -> $9.00
# Then if the day is Tuesday, take $2.00 off the result.
# Ask:   Age:
# Ask:   Day:
# Print: Ticket: $10.00

age = int(input("Age :  "))
day = input("Day :  ")

price = 12.00

if age < 13 :
  price = 8.00
elif age >= 65 :
  price = 9.00

if day.lower() == "tuesday" :
  price = price - 2.00


print(f"Ticket: ${price:.2f}")
