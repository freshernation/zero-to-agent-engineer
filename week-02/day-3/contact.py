contact = {
    "name": "Ana Silva",
    "email": "ana@example.com",
    "city": "Lisbon",
}

# Print:
#   Name: Ana Silva
#   Email: ana@example.com
#   City: Lisbon
#
# Then add a "phone" of 555-0182 and print:
#   Fields: 4
#   Phone: 555-0182
#   Has fax: False

contact = {
    "name": "Ana Silva",
    "email": "ana@example.com",
    "city": "Lisbon",
}
print(f"Name:{contact['name']}")
print(f"Email:{contact['email']}")
print(f"City:{contact['city']}")

contact["phone"] = "555-0182"

print(f"Fields: {len(contact)}")
print(f"Phone:{contact['phone']}")
print(f"Has fax:{'fax' in contact}")
     
