#dictionary creation
mobile = {
    "brand" : "Samsung",
    "model" : "S21",
    "price" : "150000"
}
#price update
new_price = input("enter price")
mobile["price"] = new_price
#color
user_color = input("enter color")
mobile["color"] = user_color
print(mobile)