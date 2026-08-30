# TO-DO LIST

import json
import os
from datetime import datetime


FILE_NAME = "tasks.json"


# ------------------------------------------------------------
# LOAD TASKS
# ------------------------------------------------------------

def load_tasks():
    """Load tasks from the JSON file."""

    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):
        return []


# ------------------------------------------------------------
# SAVE TASKS
# ------------------------------------------------------------

def save_tasks(tasks):
    """Save tasks to the JSON file."""

    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# ------------------------------------------------------------
# DISPLAY TASK
# ------------------------------------------------------------

def display_task(task, number):
    """Display one task."""

    status = "✓" if task["completed"] else " "

    print(
        f"{number}. [{status}] "
        f"{task['title']} "
        f"| Priority: {task['priority']} "
        f"| Due: {task['due_date']}"
    )


# ------------------------------------------------------------
# VIEW TASKS
# ------------------------------------------------------------

def view_tasks(tasks):
    """Display all tasks."""

    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n" + "=" * 75)
    print("                         YOUR TASKS")
    print("=" * 75)

    for index, task in enumerate(tasks, start=1):
        display_task(task, index)

    print("=" * 75)


# ------------------------------------------------------------
# ADD TASK
# ------------------------------------------------------------

def add_task(tasks):
    """Add a new task."""

    print("\n---------- ADD TASK ----------")

    title = input("Enter task: ").strip()

    if not title:
        print("Task cannot be empty.")
        return

    # Priority
    print("\nPriority:")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    priority_choice = input("Choose priority (1-3): ").strip()

    priority_map = {
        "1": "High",
        "2": "Medium",
        "3": "Low"
    }

    priority = priority_map.get(priority_choice, "Medium")

    # Due date
    due_date = input(
        "Enter due date (YYYY-MM-DD) or press Enter to skip: "
    ).strip()

    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Due date set to None.")
            due_date = "None"
    else:
        due_date = "None"

    task = {
        "title": title,
        "priority": priority,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print("\nTask added successfully!")


# ------------------------------------------------------------
# REMOVE TASK
# ------------------------------------------------------------

def remove_task(tasks):
    """Remove a task."""

    if not tasks:
        print("\nNo tasks available.")
        return

    view_tasks(tasks)

    try:
        number = int(input("\nEnter task number to remove: "))

        if 1 <= number <= len(tasks):

            removed = tasks.pop(number - 1)

            save_tasks(tasks)

            print(
                f"\nTask '{removed['title']}' removed successfully!"
            )

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# ------------------------------------------------------------
# MARK TASK COMPLETED
# ------------------------------------------------------------

def complete_task(tasks):
    """Mark a task as completed."""

    if not tasks:
        print("\nNo tasks available.")
        return

    view_tasks(tasks)

    try:
        number = int(input("\nEnter task number to complete: "))

        if 1 <= number <= len(tasks):

            task = tasks[number - 1]

            if task["completed"]:
                print("\nTask is already completed.")
            else:
                task["completed"] = True

                save_tasks(tasks)

                print(
                    f"\nTask '{task['title']}' marked as completed!"
                )

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# ------------------------------------------------------------
# EDIT TASK
# ------------------------------------------------------------

def edit_task(tasks):
    """Edit an existing task."""

    if not tasks:
        print("\nNo tasks available.")
        return

    view_tasks(tasks)

    try:
        number = int(input("\nEnter task number to edit: "))

        if not 1 <= number <= len(tasks):
            print("Invalid task number.")
            return

        task = tasks[number - 1]

        print("\nPress Enter to keep the existing value.")

        new_title = input(
            f"Task [{task['title']}]: "
        ).strip()

        if new_title:
            task["title"] = new_title

        print("\nPriority:")
        print("1. High")
        print("2. Medium")
        print("3. Low")

        new_priority = input(
            f"Priority [{task['priority']}]: "
        ).strip()

        priority_map = {
            "1": "High",
            "2": "Medium",
            "3": "Low"
        }

        if new_priority in priority_map:
            task["priority"] = priority_map[new_priority]

        new_date = input(
            f"Due date [{task['due_date']}]: "
        ).strip()

        if new_date:

            try:
                datetime.strptime(new_date, "%Y-%m-%d")
                task["due_date"] = new_date

            except ValueError:
                print("Invalid date. Existing date kept.")

        save_tasks(tasks)

        print("\nTask updated successfully!")

    except ValueError:
        print("Please enter a valid number.")


# ------------------------------------------------------------
# SEARCH TASKS
# ------------------------------------------------------------

def search_tasks(tasks):
    """Search tasks by title."""

    if not tasks:
        print("\nNo tasks available.")
        return

    keyword = input(
        "\nEnter keyword to search: "
    ).strip().lower()

    results = []

    for task in tasks:

        if keyword in task["title"].lower():
            results.append(task)

    if not results:
        print("\nNo matching tasks found.")
        return

    print("\n========== SEARCH RESULTS ==========")

    for index, task in enumerate(results, start=1):
        display_task(task, index)

    print("=" * 37)


# ------------------------------------------------------------
# FILTER TASKS
# ------------------------------------------------------------

def filter_tasks(tasks):
    """Show pending or completed tasks."""

    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n1. Show Pending Tasks")
    print("2. Show Completed Tasks")

    choice = input("Choose an option: ").strip()

    if choice == "1":

        filtered = [
            task for task in tasks
            if not task["completed"]
        ]

        title = "PENDING TASKS"

    elif choice == "2":

        filtered = [
            task for task in tasks
            if task["completed"]
        ]

        title = "COMPLETED TASKS"

    else:
        print("Invalid choice.")
        return

    print(f"\n========== {title} ==========")

    if not filtered:
        print("No tasks found.")
        return

    for index, task in enumerate(filtered, start=1):
        display_task(task, index)


# ------------------------------------------------------------
# STATISTICS
# ------------------------------------------------------------

def show_statistics(tasks):
    """Display task statistics."""

    total = len(tasks)

    completed = sum(
        1 for task in tasks
        if task["completed"]
    )

    pending = total - completed

    high_priority = sum(
        1 for task in tasks
        if task["priority"] == "High"
    )

    medium_priority = sum(
        1 for task in tasks
        if task["priority"] == "Medium"
    )

    low_priority = sum(
        1 for task in tasks
        if task["priority"] == "Low"
    )

    print("\n" + "=" * 40)
    print("             STATISTICS")
    print("=" * 40)

    print(f"Total Tasks       : {total}")
    print(f"Completed Tasks   : {completed}")
    print(f"Pending Tasks     : {pending}")

    print("\nPriority:")
    print(f"High              : {high_priority}")
    print(f"Medium            : {medium_priority}")
    print(f"Low               : {low_priority}")

    if total > 0:
        percentage = (completed / total) * 100
        print(f"\nCompletion Rate   : {percentage:.1f}%")

    print("=" * 40)


# ------------------------------------------------------------
# CLEAR ALL TASKS
# ------------------------------------------------------------

def clear_tasks(tasks):
    """Delete all tasks."""

    if not tasks:
        print("\nThere are no tasks to clear.")
        return

    confirmation = input(
        "\nAre you sure you want to delete ALL tasks? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":

        tasks.clear()

        save_tasks(tasks)

        print("\nAll tasks have been deleted.")

    else:
        print("\nOperation cancelled.")


# ------------------------------------------------------------
# MAIN MENU
# ------------------------------------------------------------

def main():

    tasks = load_tasks()

    while True:

        print("\n")
        print("=" * 50)
        print("              TO-DO LIST")
        print("=" * 50)

        print("1.  View Tasks")
        print("2.  Add Task")
        print("3.  Remove Task")
        print("4.  Mark Task Completed")
        print("5.  Edit Task")
        print("6.  Search Tasks")
        print("7.  Filter Tasks")
        print("8.  Task Statistics")
        print("9.  Clear All Tasks")
        print("10. Exit")

        print("=" * 50)

        choice = input(
            "Enter your choice (1-10): "
        ).strip()

        if choice == "1":
            view_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            remove_task(tasks)

        elif choice == "4":
            complete_task(tasks)

        elif choice == "5":
            edit_task(tasks)

        elif choice == "6":
            search_tasks(tasks)

        elif choice == "7":
            filter_tasks(tasks)

        elif choice == "8":
            show_statistics(tasks)

        elif choice == "9":
            clear_tasks(tasks)

        elif choice == "10":
            print("\nThank you for using the Advanced To-Do List!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice. Please select 1-10.")


# ------------------------------------------------------------
# PROGRAM START
# ------------------------------------------------------------

if __name__ == "__main__":
    main()
