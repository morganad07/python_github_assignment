# Simple study time tracker program

# 1. Welcome the user
print("Welcome to my Python program!")

# 2. Ask the user for input
hours = input("How many hours did you study today? ")

# 3. Convert input to number with error handling
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()

# 4. Perform a calculation
weekly_hours = hours * 7

# 5. Display the result clearly
print(f"You are on track to study {weekly_hours} hours this week.")
