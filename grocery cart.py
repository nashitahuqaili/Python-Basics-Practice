#item detal
item = input("Enter the name of item").strip().capitalize()
quantity = input("Enter quantity")
main_item = (item, quantity)
#list of item
cart = ["Milk", "Ice cream", "Cola Next", "Bread", "Noodles"]
cart.insert(0, item)
#remove item
remove_item = input("Enter item to remove").strip().capitalize()
cart.remove(remove_item)
#lenght and slicing
print("Total item in cart:", len(cart))
print("First two item:", cart[0:2])
#tuple unpacking
itemname, qty = main_item
print("main_item=", itemname, "Quantity=", qty)
