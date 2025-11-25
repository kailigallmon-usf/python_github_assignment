print("Welcome to my Python program!") # Greet the user

daily_savings = input("How much money have you saved today?") # Asks the user for input

daily_savings = float(daily_savings) # Convert input to float
weekly_savings = daily_savings * 7 # Calculate weekly savings

print(f"You are on track to save ${weekly_savings:.2f} this week!") # Display weekly savings

try:
    daily_savings = float(daily_savings) # Convert input to float
except ValueError: # Handle invalid input
    print("Please enter a valid number for your daily savings.") # Prompt for valid input
    exit() # Exit the program if input is invalid