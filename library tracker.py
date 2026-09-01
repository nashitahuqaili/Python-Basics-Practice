#first book details
user1 = input("Enter book name:").strip().capitalize()
price = input("Enter price:")
book1 = (user1, price)

#initial list and adding first book
book =["Maths", "Physics"]
book.append(user1)

#new book for index
newbook = input("Enter a book to insert at start").strip().capitalize()
book.insert(0, newbook)

#remove book
removebook = input("Enter the book name to remove").strip().capitalize()
book.remove(removebook)

#length and slicing
print("Total book left: ", len(book))
print("First 2 books:", book[0:2])

#tuple unpacking
title, cost = book1
print("Book Title:", title)
print("Price:", cost)