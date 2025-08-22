#Define the menu of hotel
menu = {
    'Pizza':40,
    'Burger':30,
    'Sandwich':20,
    'Pasta':50,
    'French Fries':25,
    'Soft Drink':15,
    'Ice Cream':35,
    'Salad':20,
    'Coffee':10,
    'Tea':10,
    'Fish and Chips':55,
    'Vegetable Stir Fry':40,
}

#Greet

print("Welcome to the Hotel Delhi!")
print("Pizza: Rs 40\nBurger: Rs 30\nSandwich: Rs 20\nPasta: Rs 50\nFrench Fries: Rs 25\nSoft Drink: Rs 15\nIce Cream: Rs 35\nSalad: Rs 20\nCoffee: Rs 10\nTea: Rs 10\nFish and Chips: Rs 55\nVegetable Stir Fry: Rs 40")

order_total = 0


item_1 = input("Enter the first item you want to order: ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your item {item_1} has been added to your order")
else:
    print(f"Ordered item {item_1} is not available yet!")

another_order = input("Do you want to order another item? (Yes/No) ")
if another_order == "Yes":
    item_2 = input("Enter the name of second item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Item {item_2} has been added to your order")
    else:
        print(f"Ordered item {item_2} is not available yet!")

print(f"Your total order amount to pay is Rs {order_total}")

print(f"Thank you for visiting Hotel Delhi!")