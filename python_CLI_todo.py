import sys #allows for Python's built-in system functions to be called, in this case we use sys.exit() to quit the program. 

def add_tasks(tasks): #Add tasks function
    while True: #Add a while loop so they can add more than one task at a time. 
        task_name = input("Enter a task (or type 'done' to return to menu): ").strip() #Input prompt that strips any empty spaces at beginning or end.
        if task_name.lower() == "done":
            break #Break the loop to return to meno if user types "done", also accepts any variations of "Done", due to .lower.
        elif not task_name:
            print("Task cannot be empty.") #Prints an error if the task name is left empty. 
        else:
            tasks.append(task_name) #If a task is appropriately typed, it is added to 
            print(f"Added: {task_name}")


def view_tasks(tasks): #View tasks function
    if not tasks: 
        print("No tasks in your list yet.") #If task list is empty, prints this error.
    else:
        for i, item in enumerate(tasks, start=1): #If there are tasks, it creates a list using enumerate, and start=1 makes it so that the list starts at 1, not 0 like the index
            print(f"{i}. {item}")
    input("\nPress Enter to return to the menu...") #At any time they can press enter to return to main menu by completing this code block.


def delete_tasks(tasks): #Delete tasks function
    while True: #Creates a loop that allows multiple tasks to be deleted at once. 
        if not tasks:
            input("You have no more items to delete. Press Enter to return to the main menu: ") #If there are no tasks in the list, this is shown. 
            break
        for i, item in enumerate(tasks, start=1): #Again, creates numbered list as above. 
            print(f"{i}. {item}")
        delete_item = input("Which item would you like to delete?: ").strip() #Prompt for item to be deleted, using strip. 
        try:
            task_index = int(delete_item) - 1 #Which task to be deleted based on the number given, minus 1, to match the index number correctly. 
            if 0 <= task_index < len(tasks):  #Check to see if the number given is within the length of the list.
                removed = tasks.pop(task_index) #If it is, remove the task from the list using .pop.
                print(f"Removed: {removed}") #Message saying the item was removed successfully. 
                again = input("Delete another item? (y/n): ").strip().lower() #Prompt to ask if they would like to delete another item. 
                while again not in ("y", "n"): #If they don't type "y" or "n"
                    print("Please enter 'y' or 'n'.") #Error thrown if they don't type one of those.
                    again = input("Delete another item? (y/n): ").strip().lower() #Show prompt again.
                if again == "n": #Typing n finishs block and returns to menu.
                    break
            else:
                print("That number is out of range.") #Error handling for numbers out of range
        except ValueError:
            print("Please enter a valid number.") #Error handling for invalid input, like letters


def menu(tasks): #Menu functions
    while True: 
        print("\nWelcome to your To-Do App") #Welcome message
        print("1. Add Tasks")
        print("2. View Tasks")
        print("3. Delete Tasks")
        print("4. Quit")
        choice = input("Select an option (1-4): ") #Prompt asking for an input for a menu item.
        if choice == "1":
            add_tasks(tasks) #If 1 is selected, run add_tasks
        elif choice == "2":
            view_tasks(tasks) #If 2 is selected, run view_tasks
        elif choice == "3":
            delete_tasks(tasks) #If 3 is selected, run delete_tasks
        elif choice == "4":
            print("Goodbye!") #If 4 is selected, print "Goodbye!" and exit the program. 
            sys.exit()
        else:
            print("Please enter a number between 1 and 4.") #Error handling for if anything other that 1-4 is typed. 


if __name__ == "__main__": #Launches the CLI
    try:
        menu([])
    except KeyboardInterrupt: #Handles KeyboardInterrupt with error message and exit of program. 
        print("\nGoodbye!")
        sys.exit()