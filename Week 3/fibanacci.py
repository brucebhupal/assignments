n = int(input("Enter the number of terms: "))

a, b = 0, 1   # first two terms

print("Fibonacci Sequence:")
for i in range(n):
    print(a)
    a, b = b, a + b
