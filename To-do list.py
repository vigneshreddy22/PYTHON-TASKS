import os

TASKS_FILE = "tasks.txt"

# Load tasks from file
def load_tasks():
    tasks = []
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as file:
            for line in file:
                description, completed = line.strip().split('|')
                tasks.append({"description": description, "completed": completed == "True"})
    return tasks

# Save tasks to file
def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        for task in tasks:
            file.write(f"{task['description']}|{task['completed']}\n")

# Display tasks
def display_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        for idx, task in enumerate(tasks, 1):
            status = "✅" if task["completed"] else "❌"
            print(f"{idx}. {task['description']} [{status}]")
    print()

# Add task
def add_task(tasks):
    description = input("Enter task description: ")
    tasks.append({"description": description, "completed": False})
    print("Task added successfully.\n")

# Delete task
def delete_task(tasks):
    display_tasks(tasks)
    try:
        idx = int(input("Enter the task number to delete: ")) - 1
        if 0 <= idx < len(tasks):
            tasks.pop(idx)
            print("Task deleted.\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Mark task as complete
def complete_task(tasks):
    display_tasks(tasks)
    try:
        idx = int(input("Enter the task number to mark as completed: ")) - 1
        if 0 <= idx < len(tasks):
            tasks[idx]["completed"] = True
            print("Task marked as completed.\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Main loop
def todo_manager():
    tasks = load_tasks()

    while True:
        print("\n📋 To-Do List Manager")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == '1':
            display_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            delete_task(tasks)
        elif choice == '4':
            complete_task(tasks)
        elif choice == '5':
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-5.\n")

# Run the manager
todo_manager()