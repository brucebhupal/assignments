# Program to search for an item in a list

items = ["bmw", "volvo", "Benz", "Hyundi", "Honda"]

search_item = input("Enter the item to search: ")

if search_item in items:
    print(f"'{search_item}' is found in the list!")
else:
    print(f"'{search_item}' is not in the list.")
