todo_list = []
completed_tasks = []

def show_tasks():
    if not todo_list:
        print("No tasks yet.")
    else:
        print("\n--- Pending Tasks ---")
        for i, task in enumerate(todo_list, 1):
            print(f"{i}. {task}")

def add_task(task):
    todo_list.append(task)
    print("Task added.")

def complete_task(index):
    if 0 < index <= len(todo_list):
        completed = todo_list.pop(index - 1)
        completed_tasks.append(completed)
        print(f"Completed: {completed}")
    else:
        print("Invalid task number.")

def show_completed_tasks():
    if not completed_tasks:
        print("No completed tasks yet.")
    else:
        print("\n--- Completed Tasks ---")
        for i, task in enumerate(completed_tasks, 1):
            print(f"{i}. {task}")

while True:
    print("\n=== To-Do List ===")
    print("1. View Pending Tasks")
    print("2. Add Task")
    print("3. Complete Task")
    print("4. View Completed Tasks")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == '1':
        show_tasks()
    elif choice == '2':
        task = input("Enter task: ")
        add_task(task)
    elif choice == '3':
        show_tasks()
        try:
            idx = int(input("Enter task number to mark complete: "))
            complete_task(idx)
        except ValueError:
            print("Please enter a valid number.")
    elif choice == '4':
        show_completed_tasks()
    elif choice == '5':
        print("Goodbye!")
        break
    else:
        print("Invalid option.")