import json
import os
tasks_file = "tasks.json"
def load_tasks():
    if os.path.exists(tasks_file):
        with open(tasks_file, "r") as file:
            return json.load(file)
    return []

def save_tasks(task_list):
    with open(tasks_file, "w") as file:
        json.dump(task_list, file, indent=4)

def show_tasks(task_list):
    if not task_list:
        print("\nNo tasks found.\n")
        return
    print("\nYour To-Do List:")
    for index, task in enumerate(task_list, start=1):
        status = "✔️ Done" if task["completed"] else "❌ Pending"
        print(f"{index}. {task['title']} - {status}")
        if task.get("description"):
            print(f"   Description: {task['description']}")
    print()
def add_task(task_list):
    title = input("Enter task title: ")
    description = input("Enter task description (optional): ")
    task_list.append({
        "title": title,
        "description": description,
        "completed": False
    })
    save_tasks(task_list)
    print("Task added successfully!\n")
def edit_task(task_list):
    show_tasks(task_list)
    try:
        choice = int(input("Enter task number to update: ")) - 1
        if 0 <= choice < len(task_list):
            task_list[choice]["title"] = input("Enter new title: ") or task_list[choice]["title"]
            task_list[choice]["description"] = input("Enter new description: ") or task_list[choice]["description"]
            save_tasks(task_list)
            print("Task updated successfully!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Invalid input. Please enter a number.\n")
def complete_task(task_list):
    show_tasks(task_list)
    try:
        choice = int(input("Enter task number to mark as complete: ")) - 1
        if 0 <= choice < len(task_list):
            task_list[choice]["completed"] = True
            save_tasks(task_list)
            print("Task marked as complete!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Invalid input. Please enter a number.\n")


def remove_task(task_list):
    show_tasks(task_list)
    try:
        choice = int(input("Enter task number to delete: ")) - 1
        if 0 <= choice < len(task_list):
            deleted = task_list.pop(choice)
            save_tasks(task_list)
            print(f"Task '{deleted['title']}' deleted successfully!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Invalid input. Please enter a number.\n")


def main():
    task_list = load_tasks()

    while True:
        print("=== TO-DO LIST MENU ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Edit Task")
        print("4. Mark Task as Complete")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_tasks(task_list)
        elif choice == "2":
            add_task(task_list)
        elif choice == "3":
            edit_task(task_list)
        elif choice == "4":
            complete_task(task_list)
        elif choice == "5":
            remove_task(task_list)
        elif choice == "6":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
