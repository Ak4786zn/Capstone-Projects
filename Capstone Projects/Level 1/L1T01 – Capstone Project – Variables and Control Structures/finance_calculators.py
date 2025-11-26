import math 
"""
Main function is to run he interest and bond calculator program 
Allows the user to choose between investment and bond calculations.
"""
# Display's welcome message
print("Welcome to the finance calculator!")

# Display's menu options for user
print("\nWhat would you like to calculate?")
print("Enter 'investment' for investment interest calculation.")
print("Enter 'bond' for home repayment calculation.")
print("Enter 'exit' to quit")

# Promts user to enter a choice and convert to lower case 
choice = input("Please enter a choice from the above:").lower()

# If user selects 'investment', calculate investment resturns
if choice == "investment":
    amount_deposited = float(input("Please enter the amount you would like to deposit: \n"))
    interest_rate = int(input("Please enter the desired interest rate: \n"))
    number_of_years = int(input("Please enter the number of years you want to invest: \n"))
    type_of_interest = input("Please enter the the type of investment: simple or compound \n")

# Developing conditional statements with respect to indentation so that the users input is displayed based on type of interest
# Developing statement for simple or compound interest dependent on user input

    r = interest_rate / 100

    if type_of_interest == "simple":
        total_amount = round(amount_deposited * (1 + r * number_of_years), 2)
        print(f"\nAfter {number_of_years} years at {interest_rate}%, you will get R{total_amount}.")
    elif type_of_interest == "compound":
        total_amount = round(amount_deposited * math.pow(1 + r, number_of_years), 2)
        print(f"\nAfter {number_of_years} years at {interest_rate}%, you will get R{total_amount}.")

# Now we move onto the second part that focuses on the bond calculator
# Here we ask the user to input the value of the property, interest rate and duration.

elif choice == "bond":

    value_of_house = int(input("Please declare the value of the house: \n"))
    interest_rate = int(input("Please enter the desired interest rate: \n"))
    number_of_months = int(input("Please enter the number of months you want to pay on the bond: \n"))

# Now we develop the bond calculation
    payment_monthly = round((interest_rate/100/12 * value_of_house) / (1 - math.pow((1+ interest_rate/100/12), (-1 * number_of_months))), 2)


# Displays results below from user input
    print("You will need to pay R{} every month.".format(payment_monthly))

# Error to display invalid selection
else:
    print("Your selection is incorrect. Please select 'Investment' or 'Bond'. ")