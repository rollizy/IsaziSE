# Dependency injection
from datetime import date
import os 
import json


# Global variables
selected_option = ''
tasks = []


# Displays menu options to the user 
def menuFunction():
    """
    This functions displays menu options to the user screen.
    Allows the user to select and option, captures the user's option and returns it to the main()
    """
    while True:
        print("# ===== FlowState Planner ====")
        print("1. Add a New Task")
        print("2. Add Sub-Tasks (for Big Tasks)")
        print("3. View All Tasks")
        print("4. Enter Focus Mode")
        print("5. Complete a Task")
        print("6. View Weekly Dashboard")
        print("7. Exit")
        selected_option = int(input(":") )

        # Validate the user's selection and only allow their selection if it matches the below number
        if selected_option != ''  and selected_option in [1,2,3,4,5,6,7]:

            # Return the selected user choice to the calling main function()
            return  selected_option
        else:
            # If the user select a number outside of 1 to 7, give them and error
            print("Enter a number between 1 and 7")


# This function is used to print a horizontal line only
def printLine():
    """
    This function is used to print a horizontal line only
    """

    print('-----------------------------------------------------')



# View all saved tasks
def viewAllTasks():
    """
    This function checks if there are any tasks store in the task[] and prints them out if any exists.
    """
    if len(tasks) > 0 :
        print(tasks)
    else:
        print("You do not have any tasks saved yet!")    
        main()



# Allows the adding of new tasks
def AddAnewTask():
    """
    Allows the adding of new tasks, in preparation for storing them in the tasks.json file
    """
    print("========================= Add New Task =======================")
    print("Instructionds : To add a new task, please provide the following details for each task, eg:\n")
    print("title : e.g Finish Proposal")
    print("category : e.g Urgent / Important / Later / Big Tasks ")
    print("status : e.g Pending / Completed / Over Due/ No Longer Needed")

    printLine()
   
    while True:

        # Capture and validate title
        title = input("Enter a title for you task: \n").strip().title()
        if title != '':
            

            # Capture and validate catergory
            catergory = input("Enter a catergory. Choose between (Urgent,Important,Later and Big Task): \n").strip().title()            
            if catergory != '' and catergory.isalpha() and catergory.title() in ['Urgent','Important','Later']:

                # Capture and validate Status
                status =  input("Enter a status for your task. Choose between( Pending, Completed, Overdue, or No Longer Needed.): \n").strip().title()
                if status != '' and status.isalpha() and status.title() in ['Pending','Completed','Overdue','No Longer Needed']:

                
                    # Capture and validate due date
                    due_date_year = int( input("Enter the YEAR this project is due, e.g 2025 \n").strip() )
                    due_date_month = int( input("Enter the MONTH this project is due, e.g 11 \n").strip() )
                    due_date_day = int( input("Enter the DAY of the month this project is due, e.g 25 :\n").strip() )
                    
                    if due_date_day != '' and due_date_month != '' and due_date_year != '':

                        # Make a new date object
                        due_date = date(due_date_year,due_date_month,due_date_day)

                        # Get the date diffence between the today and the due date
                        days_left = due_date - date.today()            

                        # Check if the due date has not passed
                        if days_left.days < 1 :

                            print("Your due date must not be in the past.")
                            print("Start over, this time please enter a due date that is ahead of today's date")
                            printLine()
                        else:
                            # print('days left till due date: ',days_left)
                            saveNewTask(title,catergory,status,due_date)
                            del title, catergory, status,due_date_year,due_date_month,due_date_day, due_date,days_left

                            # Check if the user wants to add a new task
                            print("Do you want to add a new task? n / y")
                            selection = input("\n:").strip().lower()

                            if selection != '' and selection.isalpha():
                                  
                                  if selection == 'y':
                                    # Re-Run the Add a new task function
                                    AddAnewTask()

                                    # Exit the loop and go back to the main function
                                  elif selection == 'n':
                                    main()



                else:
                    print("Start over, this time please enter valid Status:")
                    printLine()
            else:
                print("Start over, this time please enter valid catergory:")
                printLine()

        else:
            print("Start over, this time please enter valid title.")
            printLine()



# This function writes each new task into the Task.json file
def saveNewTask(title,catergory,status,due_date):
    """
    This function writes each new task into the Task.json file
    """

    # Save the new task into the task dictionary
    if len(tasks) == 0:
        tasks_id = 1
    elif len(tasks) > 0 :
        tasks_id = len(tasks) +  1


    # Prepare new_task object
    new_task = { 
        'id': tasks_id,
        'title':title,
        'catergory':catergory,
        'due_date':str(due_date),
        'status':status
    }

    # save newly recorded task to the task list
    tasks.append(new_task)

    # alert the user that the addition of the task was successfull 
    print("New task added successfully!")

    # Create a new directory called "AllTasks" or open an existing one called "AllTasks"
    os.makedirs("AllTasks", exist_ok = True)

    # Write task to file 
    # Create directory
    with open("AllTasks/Tasks.json", "w", encoding='utf-8') as f:
        json.dump(tasks, f, indent=4, ensure_ascii=False)






# This function adds subtakst to existing tasks
def AddSubTasksForBigTasks():
    """
    This function adds subtakst to existing tasks
    """
    
    print("AddSubTasksForBigTasks")




# This is gateway method to the application
def main():
    """
    This is gateway method to the application
    """
    
    # Navigate the user based on the selected number
    user_selection = menuFunction()

    if user_selection == 1:
        AddAnewTask()
    elif user_selection == 2:
        print("Add subtask for Big Task")
    elif user_selection == 3:
        viewAllTasks()
    elif user_selection == 4:
        print("View All Tasks")
    elif user_selection == 5:
        print("Enter Focus Mode")
    elif user_selection == 6:
        print("View Weekly Dashboard")
    elif user_selection == 7:
        print("Exit")


