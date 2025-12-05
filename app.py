# Dependencie injection
import os
import json

# This module holds all the logic for the Flow State Planner App 
tasks = []

# Example (Python)
# tasks = [
#         {
#             "title": "Finish Proposal",
#             "category": "Big Task",
#             "due_date": "2025-05-15",
#             "status": "Pending",
#         }
# ]



# Display the Menu options to the users
def showMenu():
    """
    # Displays the Menu options to the users.
    """
    print("===== FlowState Planner =====")
    print("1. Add a New Task")
    print("2. Add Sub-Tasks (for Big Tasks)")
    print("3. View All Tasks")
    print("4. Enter Focus Mode")
    print("5. Complete a Task")
    print("6. View Weekly Dashboard")
    print("7. Exit")

    # Capture user option
    selected_option = input("Select an option:\n")
    
    # Check if the value is not empty
    # Check if the selected value/option is actual number
    # Check if the selected value/option is betweeen 1 and 7 
    if selected_option != '' and selected_option.isdigit() and int(selected_option) in [1,2,3,4,5,6,7]:
        return int(selected_option)
    else:
        print("Please insert an valid between 1 and 7")


# This function allow a user to add / create new tasks
def addNewTask():
    """
    This function allow a user to add / create new tasks

    """
    print("========================= Add New Task =======================")
    print("Instructionds : To add a new task, please provide the following details for each task, eg:\n")
    print("title : e.g Finish Proposal")
    print("category : e.g Urgent / Important / Later / Big Tasks ")
    print("status : e.g Pending / Completed / Over Due/ No Longer Needed")

    print("---------------------------------------------------------------------")
    # Capture task details
    title = input("What is the title of your task?:\n").strip().title() 
    # Valudate title
    if title != '' and title.isalpha():

        catergory = input("What is the catergory of your task?:\n").strip().title() 
        # Validate catergoy
        if catergory != '' and catergory.isalpha():

            status = input("What is the status of your task?:\n").strip().title() 
            # Validate status
            if status != '' and status.isalpha():
                
                # Save the task permanently
                saveTask(title,catergory,status)
                print("Task has been successfully added!")

            else:

                print("Please enter a valid status")

        else:
            print("Please enter a valid catergory")
    
    else:
        print("Please enter a valid title")



# Safe new Task
def saveTask(title,catergory,status):

    # Create a new task object
    new_task = {
        "title":title,
        "catergory":catergory,
        "status":status

    }

    # save to Task array
    tasks.append(new_task)

    # Create or access existing folder 
    os.makedirs("TaskData", exist_ok = True)

    
    # Save task to file 
    with open("TaskData/Task.json", "w", encoding='utf-8') as openedFile:
        json.dump(tasks,openedFile, indent = 4, ensure_ascii=False)
    




# The gateway to the app
def main():
    user_selection = showMenu()

    # Deliberate user select and route them the appropriate function
    if user_selection == 1:
        addNewTask()
    elif user_selection == 2:
        print("Add subtask for Big Task")
    elif user_selection == 3:
        print("View All Tasks")
    elif user_selection == 4:
        print("View All Tasks")
    elif user_selection == 5:
        print("Enter Focus Mode")
    elif user_selection == 6:
        print("View Weekly Dashboard")
    elif user_selection == 7:
        print("Exit")



