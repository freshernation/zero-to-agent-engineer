# Day 2, exercise 4
# Tax is 8% - put the rate in a variable.
# Ask:   Price:
# Ask:   Quantity:
# Print: Subtotal: $25.00
#        Tax: $2.00
#        Total: $27.00

tax_rate = 0.08

price = float(input("Price: "))
quantity = int(input("Quantity: "))

subtotal = price * quantity
tax = subtotal * tax_rate
total = subtotal + tax

print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax: ${tax:.2f}")
print(f"Total: ${total:.2f}")
