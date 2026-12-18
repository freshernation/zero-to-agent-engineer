words = ["apple", "banana", "apple", "cherry", "banana", "apple"]

# Count them, print in alphabetical order:
#   apple: 3
#   banana: 2
#   cherry: 1

word = ["apple", "banana", "apple", "cherry", "banana", "apple"]
counts = {}
for word in words:
  if word in counts:
    counts[word] += 1
  else:
    count[word] = 1

for word in sorted[counts]:
  print(f"{word}: {counts[word]}")
