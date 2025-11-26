# Python program to read data from a txt file containing items.
# Reference: Shaun Hogan, Senior Software Engineer
from tabulate import tabulate

# ========The beginning of the class==========
class Shoe:
    """
    A class to represent a shoe item in the inventory.
    """
    def __init__(self, country, code, product, cost, quantity):
        """
        In this function, you must initialise the following attributes:
            ● country,
            ● code,
            ● product,
            ● cost, and
            ● quantity.
        """
        self.country = country
        self.code = code
        self.product = product
        self.cost = float(cost)
        self.quantity = int(quantity)

    def get_cost(self):
        """
        Add the code to return the cost of the shoe in this method.
        """
        return self.cost

    def get_quantity(self):
        """
        Add the code to return the quantity of the shoes.
        """
        return self.quantity

    def __str__(self):
        """
        Add a code to returns a string representation of a class.
        """
        return f"Country: {self.country}, Code: {self.code}, Product: {self.product}, Cost: ${self.cost:,.2f}, Quantity: {self.quantity}"

# =============Shoe list===========
"""
The list will be used to store a list of objects of shoes.
"""
shoe_list = []

# ==========Functions outside the class==============
def read_shoes_data():
    """
    This function will open the file inventory.txt and read the data from this file, 
    then create a shoe object with this data and append this object to the shoe list. 
    One line in this file represents data to create one object of shoes. You must 
    use the try-except blocks in this function for error handling. Remember to skip 
    the first line using your code.
    """
    try:
        with open('inventory.txt', 'r') as file:
            next(file)  # Skip the header line
            for line in file:
                try:
                    line = line.strip().split(',')
                    if len(line) == 5:
                        shoe = Shoe(line[0], line[1], line[2], float(line[3]), int(line[4]))
                        shoe_list.append(shoe)
                except (ValueError, IndexError):
                    print(f"Skipping malformed or incomplete line: {line}")
    except FileNotFoundError:
        print("Error: The file 'inventory.txt' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def capture_shoes():
    """
    This function will allow a user to capture data about a shoe and use this data to
    create a shoe object and append this object inside the shoe list.
    """
    print("\n--- Capture New Shoe Data ---")
    try:
        country = input("Enter country: ")
        code = input("Enter product code: ")
        product = input("Enter product name: ")
        cost = float(input("Enter cost: "))
        quantity = int(input("Enter quantity: "))
        new_shoe = Shoe(country, code, product, cost, quantity)
        shoe_list.append(new_shoe)
        
        # Rewrite the entire file to reflect the new shoe
        write_to_file()
        print("Shoe captured successfully and inventory updated!")
    except ValueError:
        print("Invalid input. Please enter a number for cost and quantity.")
    except Exception as e:
        print(f"An error occurred: {e}")

def view_all():
    """
    This function will iterate over the shoe list and print the details of the shoes
    returned from the __str__ function. (Optional: you can organise your data in a
    table format by using Python’s tabulate module.)
    """
    if not shoe_list:
        print("The inventory is empty.")
        return

    print("\n--- All Shoes in Inventory ---")
    headers = ["Country", "Code", "Product", "Cost", "Quantity"]
    table_data = [[shoe.country, shoe.code, shoe.product, f"${shoe.cost:,.2f}", shoe.quantity] for shoe in shoe_list]
    print(tabulate(table_data, headers=headers, tablefmt="grid"))

def re_stock():
    """
    This function will find the shoe object with the lowest quantity, which are the
    shoes that need to be restocked. Ask the user if they want to add this quantity
    of shoes and then update it. This quantity should be updated on the file for this shoe.
    """
    if not shoe_list:
        print("The inventory is empty. Cannot restock.")
        return

    lowest_quantity_shoe = min(shoe_list, key=lambda shoe: shoe.quantity)
    
    print("\n--- Re-stocking ---")
    print(f"Lowest quantity shoe found: {lowest_quantity_shoe}")
    
    try:
        restock_amount = int(input(f"Enter quantity to add to {lowest_quantity_shoe.product}: "))
        if restock_amount > 0:
            lowest_quantity_shoe.quantity += restock_amount
            print(f"Successfully restocked. New quantity for {lowest_quantity_shoe.product}: {lowest_quantity_shoe.quantity}")
            
            # Update the inventory.txt file by rewriting the whole file
            write_to_file()
        else:
            print("Restock amount must be a positive number.")
    except ValueError:
        print("Invalid input. Please enter a number for the quantity.")

def search_shoe():
    """
    This function will search for a shoe from the list using the shoe code and return
    this object so that it will be printed.
    """
    search_code = input("Enter the shoe code to search for: ")
    found_shoe = None
    for shoe in shoe_list:
        if shoe.code.lower() == search_code.lower():
            found_shoe = shoe
            break

    if found_shoe:
        print("\nShoe found:")
        print(found_shoe)
    else:
        print("Shoe not found with that code.")

def value_per_item():
    """
    This function will calculate the total value for each item. Please keep the formula
    for value in mind; value = cost * quantity. Print this information on the console for all the shoes.
    """
    if not shoe_list:
        print("The inventory is empty. No values to calculate.")
        return
        
    print("\n--- Total Value per Item ---")
    for shoe in shoe_list:
        total_value = shoe.get_cost() * shoe.get_quantity()
        print(f"Product: {shoe.product} (Code: {shoe.code}) | Total Value: ${total_value:,.2f}")

def highest_qty():
    """
    Write code to determine the product with the highest quantity and print this shoe as being for sale.
    """
    if not shoe_list:
        print("The inventory is empty. Cannot determine highest quantity.")
        return

    highest_quantity_shoe = max(shoe_list, key=lambda shoe: shoe.quantity)
    
    print("\n--- Highest Quantity Shoe ---")
    print(f"Product with the highest quantity is '{highest_quantity_shoe.product}' (Code: {highest_quantity_shoe.code}) with {highest_quantity_shoe.quantity} units.")
    print("This shoe is now FOR SALE! 🤑")

def write_to_file():
    """
    Helper function to write the current state of shoe_list to the inventory file.
    This ensures data persistence after modifications.
    """
    try:
        with open('inventory.txt', 'w') as f:
            f.write("Country,Code,Product,Cost,Quantity\n")
            for shoe in shoe_list:
                f.write(f"{shoe.country},{shoe.code},{shoe.product},{shoe.cost},{shoe.quantity}\n")
    except Exception as e:
        print(f"Error writing to file: {e}")

#==========Main Menu=============
if __name__ == "__main__":
    # Load data once at the start of the program
    read_shoes_data()
    
    while True:
        print("\n\n======== Nike Inventory Management System ========")
        print("1. View all shoes")
        print("2. Capture a new shoe")
        print("3. Restock the lowest quantity shoe")
        print("4. Search for a shoe by code")
        print("5. Calculate total value per item")
        print("6. Find the highest quantity shoe")
        print("0. Exit")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == '1':
            view_all()
        elif choice == '2':
            capture_shoes()
        elif choice == '3':
            re_stock()
        elif choice == '4':
            search_shoe()
        elif choice == '5':
            value_per_item()
        elif choice == '6':
            highest_qty()
        elif choice == '0':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")