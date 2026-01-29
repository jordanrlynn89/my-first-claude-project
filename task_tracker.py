#!/usr/bin/env python3
"""Simple command-line task tracker with JSON persistence."""

import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"
PRIORITIES = ["low", "medium", "high"]

# ANSI color codes
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
RESET = "\033[0m"


def load_tasks():
    """Load tasks from JSON file."""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def show_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("\nNo tasks yet! Add one to get started.")
        return

    print("\n--- Your Tasks ---")
    today = datetime.now().date()
    for i, task in enumerate(tasks, 1):
        status = "[x]" if task["done"] else "[ ]"
        priority = task.get("priority", "medium")
        due = task.get("due")
        due_str = ""
        is_overdue = False
        if due:
            due_date = datetime.strptime(due, "%Y-%m-%d").date()
            if not task["done"] and due_date < today:
                due_str = f" (OVERDUE: {due})"
                is_overdue = True
            else:
                due_str = f" (due: {due})"

        # Color: green=completed, red=overdue, yellow=pending
        if task["done"]:
            color = GREEN
        elif is_overdue:
            color = RED
        else:
            color = YELLOW

        print(f"{color}{i}. {status} [{priority}] {task['title']}{due_str}{RESET}")
    print()


def add_task(tasks):
    """Add a new task."""
    title = input("Enter task description: ").strip()
    if not title:
        print("Task description cannot be empty.")
        return

    print("Priority: 1=low, 2=medium, 3=high")
    priority_choice = input("Choose priority (1-3, default=2): ").strip()
    if priority_choice in ["1", "2", "3"]:
        priority = PRIORITIES[int(priority_choice) - 1]
    else:
        priority = "medium"

    due_date = input("Due date (YYYY-MM-DD, or press Enter for none): ").strip()
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Skipping due date.")
            due_date = None
    else:
        due_date = None

    tasks.append({"title": title, "done": False, "priority": priority, "due": due_date})
    save_tasks(tasks)
    due_str = f" due {due_date}" if due_date else ""
    print(f"Added: {title} [{priority}]{due_str}")


def complete_task(tasks):
    """Mark a task as complete."""
    show_tasks(tasks)
    if not tasks:
        return

    try:
        num = int(input("Enter task number to complete: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            save_tasks(tasks)
            print(f"Completed: {tasks[num - 1]['title']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks):
    """Delete a task."""
    show_tasks(tasks)
    if not tasks:
        return

    try:
        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"Deleted: {removed['title']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    """Main program loop."""
    tasks = load_tasks()

    print("=== Task Tracker ===")

    while True:
        print("\nOptions:")
        print("1. View tasks")
        print("2. Add task")
        print("3. Complete task")
        print("4. Delete task")
        print("5. Quit")

        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1-5.")


if __name__ == "__main__":
    main()
