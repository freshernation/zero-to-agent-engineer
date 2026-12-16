# Ask:  Item 1:
#       Item 2:
#       Item 3:
#
# Build a list from the three answers, then:
#   - append "bread"
#   - remove the FIRST item they typed, by position (you don't know what it was)
#
# Print:
#   Basket: ['milk', 'eggs', 'bread']
#   Items: 3

item1 = input("Item 1: ")
item2 = input("Item 2: ")
item3 = input("Item 3: ")
basket = [item1 , item2 , item3 ]
basket.append("bread")
basket.pop(0)
print("Basket:",basket)
print("Item:",len(basket))
