prices = [4.50, 12.00, 3.25, 7.80, 2.45]

# Print each price on its own line as $4.50, then:
#   ---
#   Total: $30.00
#   Average: $6.00
#   Highest: $12.00
#   Lowest: $2.45
#
# Build Total with an accumulator loop, NOT sum().
# max() and min() are allowed for the last two.

prices = [4.50, 12.00, 3.25, 7.80, 2.45]

total = 0

for price in prices:
  total = total + price
  print(f"{price:.2f}")
  average = total / len(prices)
print("---")  
print(f"Total:  ${total:.2f}")
print(f"Average:${average:.2f}")
print(f"Highest:${max(prices):.2f}")
print(f"Lowest: ${min(prices):.2f}")
