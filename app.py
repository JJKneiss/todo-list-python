tasks = []
def main():
    load_tasks()
    while True:    
        print("Welcome to the To-Do List App, select an option:")
        print("1. View tasks")
        print("2. Add task")
        print("3. Remove task")
        print("4. Save tasks")
        # print("5. Load tasks")
        print("5. Quit")
        choice = input("Enter your choice: ")
        if choice == "1":
            view_tasks()
        elif choice == "2":
            add_tasks()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            save_tasks()
        elif choice == "5":
            print("Saving tasks...")
            save_tasks()
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

def view_tasks():
    if not tasks:
        print("No tasks found.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
            
def save_tasks():
    global tasks
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(f"{task}\n")
            print(f"Task saved: {task}")
        print("Tasks saved to file.")
        
def load_tasks():
    global tasks
    try:
        with open("tasks.txt", "r") as f:
            tasks = [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        tasks = []

def add_tasks():
    global tasks
    print("Adding new tasks, type 'quit' to stop.")
    while True:
        add_task = input("Enter a new task: ")
        if add_task.lower() == "quit":
            break
        tasks += [add_task]
        print(f"New task added: {add_task}")
        print(f"Current tasks: {tasks}")

def remove_task():
    view_tasks()
    global tasks
    while True:
        try:
            task_number = int(input("Enter task number to remove: "))
            if 1 <= task_number <= len(tasks):
                break
            else:
                print("Invalid task number. Please try again.")
        except ValueError:
            print("Please enter a valid number.")
        finally:
            tasks.pop(task_number - 1)
    print("Task removed.")
    save_tasks()
main()