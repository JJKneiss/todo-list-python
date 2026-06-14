tasks = []
def main():
    print("Welcome to the To-Do List App")
    print("Loading existing tasks...")
    load_tasks()
    print("Setting new tasks...")
    set_tasks()
    print("Saving tasks...")
    save_tasks()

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

def set_tasks():
    global tasks
    while True:
        add_task = input("Enter a new task: ")
        if add_task.lower() == "quit":
            break
        tasks += [add_task]
        print(f"New task added: {add_task}")
        print(f"Current tasks: {tasks}")
main()