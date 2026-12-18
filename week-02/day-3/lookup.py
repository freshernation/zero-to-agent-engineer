capitals = {
    "France": "Paris",
    "Japan": "Tokyo",
    "Brazil": "Brasilia",
    "Kenya": "Nairobi",
}

# Ask:  Country:
# Print: Capital: Paris
# If it isn't in the dict: Capital: unknown
# Use .get() - do not let it crash.

capitals = {
    "France": "Paris",
    "Japan": "Tokyo",
    "Brazil": "Brasilia",
    "Kenya": "Nairobi",
}

country = input("Country: ")
capital = capital.get(country,"unknown")
print("Capital :",capital)

