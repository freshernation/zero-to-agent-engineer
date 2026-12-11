# Day 2, exercise 3
# Ask:   Celsius:
# Print: 37.0C = 98.6F        (both to ONE decimal place)
# Formula: F = C * 9 / 5 + 32

celsius = float(input("Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius:.1f}c =  {fahrenheit:.1f}F")
