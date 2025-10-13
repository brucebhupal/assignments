# Program to reverse a list using reverse()

numbers = [10, 20, 30, 40, 50]

numbers.reverse()   # modifies the list directly

print("Reversed list:", numbers)

#using slicing to reverse a list
numbers = [10, 20, 30, 40, 50]
reversed_list = numbers[::-1]

print("Original list:", numbers)
print("Reversed list:", reversed_list)
