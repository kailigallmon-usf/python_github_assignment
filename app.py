print("Welcome to my Python program!")

daily_savings = input("How much money have you saved today?") 

daily_savings = float(daily_savings)
weekly_savings = daily_savings * 7 

print(f"You are on track to save ${weekly_savings:.2f} this week!") 

try:
    daily_savings = float(daily_savings)
except ValueError:
    print("Please enter a valid number for your daily savings.")
    exit()