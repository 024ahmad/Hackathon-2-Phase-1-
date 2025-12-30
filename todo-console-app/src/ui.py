"""
User Interface Module

This module handles all user interface operations including:
- Displaying menus
- Getting user input
- Displaying tasks
- Showing error and success messages
"""

from typing import Dict, List, Tuple, Optional


def display_menu() -> None:
    """
    Display the main menu options.
    """
    print("\n=== TODO CONSOLE APP ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Mark Complete/Incomplete")
    print("5. Delete Task")
    print("6. Exit")
    print()


def get_menu_choice() -> int:
    """
    Get the user's menu choice.

    Returns:
        The selected menu option (1-6)
    """
    while True:
        try:
            choice = input("Choose an option (1-6): ").strip()
            if not choice.isdigit():
                print("Invalid option. Please enter a number (1-6).")
                continue

            choice_int = int(choice)
            if choice_int < 1 or choice_int > 6:
                print("Invalid option. Please choose 1-6.")
                continue

            return choice_int
        except (ValueError, KeyboardInterrupt):
            print("Invalid option. Please choose 1-6.")
            continue


def display_tasks(tasks: List[Dict]) -> None:
    """
    Display all tasks in a formatted table.

    Args:
        tasks: List of task dictionaries to display
    """
    if not tasks:
        print("No tasks found.")
        return

    # Print table header
    print(f"{'ID':<3} | {'Status':<8} | {'Title':<20} | {'Description'}")
    print("-" * 60)

    # Print each task
    for task in tasks:
        status = "✓" if task["completed"] else "○"
        title = task["title"][:17] + "..." if len(task["title"]) > 20 else task["title"]
        description = task["description"][:30] + "..." if len(task["description"]) > 30 else task["description"]
        print(f"{task['id']:<3} | {status:<8} | {title:<20} | {description}")


def get_task_input() -> Tuple[str, str]:
    """
    Get task input from the user.

    Returns:
        A tuple containing (title, description)
    """
    title = input("Enter task title: ").strip()

    description = input("Enter task description (optional): ").strip()

    return title, description


def get_task_id() -> int:
    """
    Get a task ID from the user.

    Returns:
        The task ID entered by the user
    """
    while True:
        try:
            task_id = input("Enter task ID: ").strip()
            if not task_id.isdigit():
                print("Invalid task ID. Please enter a number.")
                continue

            return int(task_id)
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            continue


def confirm_action(message: str) -> bool:
    """
    Confirm an action with the user.

    Args:
        message: The confirmation message to display

    Returns:
        True if user confirms, False otherwise
    """
    while True:
        response = input(f"{message} (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no.")


def display_error(message: str) -> None:
    """
    Display an error message.

    Args:
        message: The error message to display
    """
    print(f"Error: {message}")


def display_success(message: str) -> None:
    """
    Display a success message.

    Args:
        message: The success message to display
    """
    print(f"✓ {message}")