# Capstone project 2
# Python task manager program for small business owner
# allows to add username and passwords.
# program allows to assign tasks.
# stores data to txt file called users.
# reads data from txt file called tasks.
# reference: https://www.codersarts.com/

# =====importing libraries===========
import os
from datetime import datetime, date
from time import sleep

DATETIME_STRING_FORMAT = "%Y-%m-%d"

# Global lists/dictionaries to store data in memory
task_list = []
username_password = {}

# Helper function to clear the console
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

# Helper function to load tasks from tasks.txt
def load_tasks():
    global task_list
    # Clear existing data before loading a new
    task_list.clear() 
    if not os.path.exists("tasks.txt"):
        with open("tasks.txt", "w") as default_file:
            # Create empty file if it doesn't exist
            pass 
        # No tasks to load if file was just created
        return 

    try:
        with open("tasks.txt", 'r') as task_file:
            task_data = task_file.read().split("\n")
            # Remove empty lines
            task_data = [t for t in task_data if t != ""] 

        for t_str in task_data:
            try:
                task_components = t_str.split(";")
                if len(task_components) == 6:
                    curr_t = {
                        'username': task_components[0].strip(),
                        'title': task_components[1].strip(),
                        'description': task_components[2].strip(),
                        'due_date': datetime.strptime(task_components[3].strip(), DATETIME_STRING_FORMAT),
                        'assigned_date': datetime.strptime(task_components[4].strip(), DATETIME_STRING_FORMAT),
                        'completed': True if task_components[5].strip() == "Yes" else False
                    }
                    task_list.append(curr_t)
                else:
                    print(f"Skipping malformed task row: {t_str}")
            except (ValueError, IndexError) as e:
                print(f"Error parsing task data: {t_str}. Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred while loading tasks: {e}")

# Helper function to save tasks to tasks.txt
def save_tasks():
    global task_list
    try:
        with open("tasks.txt", "w") as task_file:
            task_list_to_write = []
            for t in task_list:
                str_attrs = [
                    t['username'],
                    t['title'],
                    t['description'],
                    t['due_date'].strftime(DATETIME_STRING_FORMAT),
                    t['assigned_date'].strftime(DATETIME_STRING_FORMAT),
                    "Yes" if t['completed'] else "No"
                ]
                task_list_to_write.append(";".join(str_attrs))
            task_file.write("\n".join(task_list_to_write))
    except Exception as e:
        print(f"Error saving tasks to file: {e}")

# Helper function to load users from user.txt
def load_users():
    global username_password
    # Clear existing data before loading a new
    username_password.clear() 
    if not os.path.exists("user.txt"):
        with open("user.txt", "w") as default_file:
            # Default admin user
            default_file.write("admin;password") 
            # No users to load if file was just created
        return 

    try:
        with open("user.txt", 'r') as user_file:
            user_data = user_file.read().split("\n")
            # Remove empty lines
            user_data = [u for u in user_data if u != ""] 

        for user_str in user_data:
            try:
                username, password = user_str.split(';')
                username_password[username.strip()] = password.strip()
            except ValueError:
                print(f"Skipping malformed user row: {user_str}")
    except Exception as e:
        print(f"An unexpected error occurred while loading users: {e}")

# Helper function to save users to user.txt
def save_users():
    global username_password
    try:
        with open("user.txt", "w") as out_file:
            user_data = []
            for k in username_password:
                user_data.append(f"{k};{username_password[k]}")
            out_file.write("\n".join(user_data))
    except Exception as e:
        print(f"Error saving users to file: {e}")

# Call load functions at the start of the program
load_users()
load_tasks()

# ====Login Section====
def login():
    logged_in = False
    curr_user = ""
    while not logged_in:
        print("\nLOGIN")
        curr_user = input("Username: ")
        curr_pass = input("Password: ")
        if curr_user not in username_password.keys():
            print("User does not exist")
            sleep(1)
            clear_console()
            continue
        elif username_password[curr_user] != curr_pass:
            print("Wrong password")
            sleep(1)
            clear_console()
            continue
        else:
            print("Login Successful!")
            logged_in = True
            sleep(1)
            clear_console()
    return curr_user

# Functions for menu options
def reg_user():
    '''Add a new user to the user.txt file'''
    global username_password
    while True:
        new_username = input("New Username: ").strip()
        if new_username in username_password:
            print("Username already exists. Please choose a different username.")
            continue
        else:
            break
    
    new_password = input("New Password: ").strip()
    confirm_password = input("Confirm Password: ").strip()

    if new_password == confirm_password:
        username_password[new_username] = new_password
        save_users() # Save updated users to file
        print("New user added successfully.")
    else:
        print("Passwords do not match. User not added.")
    sleep(1)
    clear_console()

def add_task():
    '''Allow a user to add a new task to tasks.txt file'''
    global task_list, username_password
    
    while True:
        task_username = input("Name of person assigned to task: ").strip()
        if task_username not in username_password.keys():
            print("User does not exist. Please enter a valid username.")
            continue
        else:
            break

    task_title = input("Title of Task: ").strip()
    task_description = input("Description of Task: ").strip()
    
    while True:
        try:
            task_due_date = input(f"Due date of task ({DATETIME_STRING_FORMAT}): ").strip()
            due_date_time = datetime.strptime(task_due_date, DATETIME_STRING_FORMAT)
            break
        except ValueError:
            print("Invalid datetime format. Please use the format specified (YYYY-MM-DD).")

    curr_date = date.today()
    
    new_task = {
        "username": task_username,
        "title": task_title,
        "description": task_description,
        "due_date": due_date_time,
        "assigned_date": curr_date,
        "completed": False
    }

    task_list.append(new_task)
    # Save updated tasks to file
    save_tasks() 
    print("Task successfully added.")
    sleep(1)
    clear_console()

def view_all():
    '''Reads tasks from tasks.txt file and prints to the console'''
    global task_list
    if not task_list:
        print("\nNo tasks to display.")
        return

    print("\n----------------------------------- ALL TASKS -----------------------------------")
    for i, t in enumerate(task_list):
        disp_str = f"Task {i+1}:\n"
        disp_str += f"Title: \t\t {t['title']}\n"
        disp_str += f"Assigned to: \t {t['username']}\n"
        disp_str += f"Date Assigned: \t {t['assigned_date'].strftime(DATETIME_STRING_FORMAT)}\n"
        disp_str += f"Due Date: \t {t['due_date'].strftime(DATETIME_STRING_FORMAT)}\n"
        disp_str += f"Task Complete?:  {'Yes' if t['completed'] else 'No'}\n"
        disp_str += f"Task Description: \n {t['description']}\n"
        print(disp_str)
        print("---------------------------------------------------------------------------------")
        sleep(0.1) # Small delay for readability

def view_mine(curr_user):
    '''Reads tasks for the current user from tasks.txt and allows interaction'''
    global task_list, username_password

    user_tasks = [t for t in task_list if t['username'] == curr_user]

    if not user_tasks:
        print(f"\nNo tasks assigned to {curr_user}.")
        return

    while True:
        print(f"\n------------------------- TASKS FOR {curr_user.upper()} -------------------------")
        for i, t in enumerate(user_tasks):
            status = 'Yes' if t['completed'] else 'No'
            overdue_status = ''
            if not t['completed'] and t['due_date'].date() < date.today():
                overdue_status = ' (OVERDUE)'
            
            disp_str = f"Task {i+1}:\n"
            disp_str += f"Title: \t\t {t['title']}\n"
            disp_str += f"Assigned to: \t {t['username']}\n"
            disp_str += f"Date Assigned: \t {t['assigned_date'].strftime(DATETIME_STRING_FORMAT)}\n"
            disp_str += f"Due Date: \t {t['due_date'].strftime(DATETIME_STRING_FORMAT)}{overdue_status}\n"
            disp_str += f"Task Complete?:  {status}\n"
            disp_str += f"Task Description: \n {t['description']}\n"
            print(disp_str)
            print("---------------------------------------------------------------------------------")

        print("\nEnter the number of the task to select, or -1 to return to the main menu.")
        task_choice_input = input("Your choice: ").strip()

        if task_choice_input == '-1':
            break
        
        try:
            task_index = int(task_choice_input) - 1
            if 0 <= task_index < len(user_tasks):
                selected_task = user_tasks[task_index]
                original_task_index_in_list = task_list.index(selected_task) # Get actual index in main list

                print(f"\nSelected Task {task_index + 1}: {selected_task['title']}")
                if selected_task['completed']:
                    print("This task is already complete. No edits or marking as complete possible.")
                    input("Press Enter to continue...")
                    clear_console()
                    continue

                edit_choice = input("Enter 'm' to mark as complete, 'e' to edit, or any other key to go back: ").lower().strip()

                if edit_choice == 'm':
                    selected_task['completed'] = True
                    save_tasks()
                    print(f"Task '{selected_task['title']}' marked as complete.")
                    input("Press Enter to continue...")
                    clear_console()
                    # Go back to main menu after marking complete
                    break 
                
                elif edit_choice == 'e':
                    if selected_task['completed']:
                        print("Cannot edit a completed task.")
                        input("Press Enter to continue...")
                        clear_console()
                        continue

                    print("\nEdit Task Options:")
                    print("1. Change assigned user")
                    print("2. Change due date")
                    edit_option = input("Enter choice (1 or 2): ").strip()

                    if edit_option == '1':
                        while True:
                            new_assigned_user = input("Enter new username for assignment: ").strip()
                            if new_assigned_user in username_password.keys():
                                selected_task['username'] = new_assigned_user
                                print(f"Assigned user changed to {new_assigned_user}.")
                                break
                            else:
                                print("User does not exist. Please enter a valid username.")
                    elif edit_option == '2':
                        while True:
                            try:
                                new_due_date_str = input(f"Enter new due date ({DATETIME_STRING_FORMAT}): ").strip()
                                new_due_date = datetime.strptime(new_due_date_str, DATETIME_STRING_FORMAT)
                                selected_task['due_date'] = new_due_date
                                print(f"Due date changed to {new_due_date_str}.")
                                break
                            except ValueError:
                                print("Invalid date format. Please use YYYY-MM-DD.")
                    else:
                        print("Invalid edit option.")
                    
                    save_tasks() # Save changes to file
                    input("Press Enter to continue...")
                    clear_console()
                    break # Go back to main menu after editing

                else:
                    print("No action taken for this task.")
                    input("Press Enter to continue...")
                    clear_console()
                    continue # Stay in view_mine loop
            else:
                print("Invalid task number.")
                input("Press Enter to continue...")
                clear_console()
        except ValueError:
            print("Invalid input. Please enter a number or -1.")
            input("Press Enter to continue...")
            clear_console()

def generate_reports():
    '''Generates task_overview.txt and user_overview.txt'''
    global task_list, username_password

    # --- Task Overview Report ---
    total_tasks = len(task_list)
    completed_tasks = sum(1 for t in task_list if t['completed'])
    uncompleted_tasks = total_tasks - completed_tasks
    overdue_tasks = sum(1 for t in task_list if not t['completed'] and t['due_date'].date() < date.today())

    percent_incomplete = (uncompleted_tasks / total_tasks * 100) if total_tasks > 0 else 0
    percent_overdue = (overdue_tasks / total_tasks * 100) if total_tasks > 0 else 0

    with open("task_overview.txt", "w") as f:
        f.write("------------------------------------ Task Overview Report ------------------------------------\n")
        f.write(f"Total number of tasks: \t\t\t\t {total_tasks}\n")
        f.write(f"Total number of completed tasks: \t\t {completed_tasks}\n")
        f.write(f"Total number of uncompleted tasks: \t\t {uncompleted_tasks}\n")
        f.write(f"Total number of overdue tasks: \t\t\t {overdue_tasks}\n")
        f.write(f"Percentage of tasks incomplete: \t\t {percent_incomplete:.2f}%\n")
        f.write(f"Percentage of tasks overdue: \t\t\t {percent_overdue:.2f}%\n")
        f.write("--------------------------------------------------------------------------------------------\n")
    print("Task overview report generated: task_overview.txt")

    # --- User Overview Report ---
    total_users = len(username_password)

    with open("user_overview.txt", "w") as f:
        f.write("------------------------------------ User Overview Report ------------------------------------\n")
        f.write(f"Total number of users: \t\t\t\t {total_users}\n")
        f.write(f"Total number of tasks: \t\t\t\t {total_tasks}\n")
        f.write("--------------------------------------------------------------------------------------------\n\n")

        for user in username_password.keys():
            user_tasks_assigned = sum(1 for t in task_list if t['username'] == user)
            user_tasks_completed = sum(1 for t in task_list if t['username'] == user and t['completed'])
            user_tasks_incomplete = user_tasks_assigned - user_tasks_completed
            user_tasks_overdue = sum(1 for t in task_list if t['username'] == user and not t['completed'] and t['due_date'].date() < date.today())

            percent_assigned_to_user = (user_tasks_assigned / total_tasks * 100) if total_tasks > 0 else 0
            percent_completed_by_user = (user_tasks_completed / user_tasks_assigned * 100) if user_tasks_assigned > 0 else 0
            percent_incomplete_by_user = (user_tasks_incomplete / user_tasks_assigned * 100) if user_tasks_assigned > 0 else 0
            percent_overdue_by_user = (user_tasks_overdue / user_tasks_assigned * 100) if user_tasks_assigned > 0 else 0

            f.write(f"User: {user}\n")
            f.write(f"  Total tasks assigned: \t\t\t {user_tasks_assigned}\n")
            f.write(f"  Percentage of total tasks: \t\t\t {percent_assigned_to_user:.2f}%\n")
            f.write(f"  Percentage completed: \t\t\t {percent_completed_by_user:.2f}%\n")
            f.write(f"  Percentage incomplete: \t\t\t {percent_incomplete_by_user:.2f}%\n")
            f.write(f"  Percentage overdue: \t\t\t\t {percent_overdue_by_user:.2f}%\n")
            f.write("--------------------------------------------------------------------------------------------\n")
    print("User overview report generated: user_overview.txt")
    sleep(1)
    clear_console()

def display_statistics(curr_user):
    '''Displays statistics about number of users and tasks from generated reports'''
    if curr_user != 'admin':
        print("Only admin can view statistics.")
        sleep(1)
        clear_console()
        return

    # Check if reports exist, if not, generate them
    if not os.path.exists("task_overview.txt") or not os.path.exists("user_overview.txt"):
        print("Report files not found. Generating reports first...")
        generate_reports()
        sleep(1) # Give a moment for files to be written

    print("\n----------------------------- SYSTEM STATISTICS -----------------------------")
    try:
        with open("task_overview.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("Task overview report is still missing despite generation attempt.")
    
    try:
        with open("user_overview.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("User overview report is still missing despite generation attempt.")
    
    print("----------------------------------------------------------------------------")
    sleep(1)
    clear_console()

# ====Main Menu====
def run_task_manager():
    curr_user = login()

    while True:
        # Load data fresh at the start of each loop iteration to reflect external changes
        load_users() 
        load_tasks()

        print()
        menu = ""
        if curr_user == 'admin':
            menu = input('''Select one of the following Options below:
r  - Registering a user
a  - Adding a task
va - View all tasks
vm - View my task
gr - Generate reports
ds - Display statistics
e  - Exit
: ''').lower().strip()
        else:
            menu = input('''Select one of the following Options below:
a  - Adding a task
va - View all tasks
vm - View my task
e  - Exit
: ''').lower().strip()

        if menu == 'r':
            reg_user()
            input("\nPress Enter to continue...")
            clear_console()
        elif menu == 'a':
            add_task()
            input("\nPress Enter to continue...")
            clear_console()
        elif menu == 'va':
            view_all()
            input("\nPress Enter to continue...")
            clear_console()
        elif menu == 'vm':
            view_mine(curr_user)
            input("\nPress Enter to continue...")
            clear_console()
        elif menu == 'gr' and curr_user == 'admin':
            generate_reports()
            input("\nPress Enter to continue...")
            clear_console()
        elif menu == 'ds' and curr_user == 'admin':
            display_statistics(curr_user)
            input("\nPress Enter to continue...")
            clear_console()
        elif menu == 'e':
            print('Goodbye!!!')
            sleep(1)
            clear_console()
            break
        else:
            print("You have made a wrong choice, Please Try again")
            input("\nPress Enter to continue...")
            clear_console()

if __name__ == "__main__":
    run_task_manager()