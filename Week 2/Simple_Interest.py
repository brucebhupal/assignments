principal_amt = float(input("Enter the Principal amount: "))
rate_of_interest = float(input("Enter the Rate of Interest: "))
time = float(input("Enter the Time (in years): "))

# Calculate Simple Interest
simple_interest = (principal_amt * rate_of_interest * time) / 100

# Display result
print("Calculating Simple Interest...")
print(f"Principal Amount: {principal_amt}")
print(f"Rate of Interest: {rate_of_interest}%")
print(f"Time: {time} years")
print(f"The Simple Interest = {simple_interest}")