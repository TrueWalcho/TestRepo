# Asking for the inputs
first_number = float(input("Choose the first number in your caculation:"))
opperation = input("Are you A) Adding, B) Subtracting, C) Multiplying, D) Dividing:")
second_number = float(input("What is your second number?:"))

# Doing the math
if opperation.upper() == "A":
    answer = first_number() + second_number
elif opperation.upper ==() "B":
    answer = first_number - second_number
elif opperation.upper() == "C":
    answer = first_number * second_number
elif opperation.upper() == "D":
    answer = first_number / second_number
else:
    print("ERROR: Please select a valid opperator")

# Printing out the answer
print(f"The answer is {answer}")