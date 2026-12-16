numbers = [10, 20, 30, 40, 50, 60, 70, 80]

# Print exactly:
#   First three: [10, 20, 30]
#   Last three: [60, 70, 80]
#   Every other: [10, 30, 50, 70]
#   Backwards: [80, 70, 60, 50, 40, 30, 20, 10]

numbers = [10, 20, 30, 40, 50, 60, 70, 80]
print("First three:", numbers[0:3])
print("Last three:", numbers[-3:])
print("Every other:", numbers[0:8:2])
print("Backwards:", numbers[::-1])
