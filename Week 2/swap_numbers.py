a=10
b=20
a,b=b,a
print("The value of a after swapping:",a)

print("The value of b after swapping:",b)

# Swapping without using third variable
a = 10
b = 20

print("Before swapping: a =", a, ", b =", b)

a = a + b   
b = a - b   
a = a - b   

print("After swapping:  a =", a, ", b =", b)
