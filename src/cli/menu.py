"""CLI menu display and input handling."""

from src.models.todo import Todo
from src.services.todo_service import TodoService


class Colors:
    """ANSI color codes for terminal output."""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    ENDC = '\033[0m'  # End color


def display_menu() -> None:
    """Display the main menu options."""
    print("\n1. Add Todo")
    print("2. View Todos")
    print("3. Update Todo")
    print("4. Delete Todo")
    print("5. Search/Filter Tasks")
    print("6. Mark Complete")
    print("7. Exit")
    print()


def display_welcome() -> None:
    """Display the welcome message on startup."""
    print("===== Alex's Productivity Suite =====")
    print("Version 1.0.0")
    print("Created by Alex")
    print("Welcome! Manage your todos with the menu below.")
    print("Note: All todos are stored in memory and will be lost when you exit.")


def display_header() -> None:
    """Display the application header."""
    print("\n===== Alex's Productivity Suite =====")


def get_menu_choice() -> str:
    """Get the user's menu choice.

    Returns:
        The user's input string
    """
    return input("Enter your choice (1-7): ").strip()


def get_description() -> str:
    """Get a todo description from the user.

    Returns:
        The user's input string
    """
    return input("Enter todo description: ")


def get_priority() -> str:
    """Get a priority level from the user.

    Returns:
        The selected priority level ('High', 'Medium', or 'Low')
    """
    print("\nSelect priority level:")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        return "High"
    elif choice == "2":
        return "Medium"
    elif choice == "3":
        return "Low"
    else:
        print("Invalid choice. Defaulting to Medium.")
        return "Medium"


def get_todo_id(prompt: str) -> int | None:
    """Get a todo ID from the user.

    Args:
        prompt: The prompt to display

    Returns:
        The parsed integer ID, or None if invalid
    """
    try:
        return int(input(prompt).strip())
    except ValueError:
        return None


def display_todo_table(todos: list[Todo]) -> None:
    """Display a formatted table of todos with colored status indicators.

    Args:
        todos: List of Todo objects to display
    """
    if not todos:
        print(f"{Colors.RED}No todos found.{Colors.ENDC}")
        return

    # Print table header
    print(f"\n{Colors.HEADER}{'ID':<4} | {'Status':<10} | {'Priority':<10} | {'Description'}{Colors.ENDC}")
    print("-" * 80)

    # Print each todo as a row in the table
    for todo in todos:
        status = f"{Colors.GREEN}[x]{Colors.ENDC}" if todo.completed else f"{Colors.RED}[ ]{Colors.ENDC}"

        # Color code for priority
        if todo.priority == "High":
            priority_colored = f"{Colors.RED}{todo.priority}{Colors.ENDC}"
        elif todo.priority == "Medium":
            priority_colored = f"{Colors.YELLOW}{todo.priority}{Colors.ENDC}"
        else:  # Low
            priority_colored = f"{Colors.BLUE}{todo.priority}{Colors.ENDC}"

        # Truncate description if too long for display
        desc = todo.description[:45] + "..." if len(todo.description) > 45 else todo.description

        print(f"{todo.id:<4} | {status:<10} | {priority_colored:<10} | {desc}")


def format_todo_list(todos: list[Todo]) -> str:
    """Format a list of todos for display.

    Args:
        todos: List of Todo objects to format

    Returns:
        Formatted string for display
    """
    if not todos:
        return "No todos found."

    lines = ["===== Your Todos =====", ""]
    lines.append("ID  | Status      | Description")
    lines.append("----|-------------|" + "-" * 50)

    for todo in todos:
        status = "[x]" if todo.completed else "[ ]"
        # Truncate description if too long for display
        desc = todo.description[:47] + "..." if len(todo.description) > 50 else todo.description
        lines.append(f"{todo.id:<4}| {status:<12}| {desc}")

    return "\n".join(lines)


def handle_add_todo(service: TodoService) -> None:
    """Handle the add todo operation.

    Args:
        service: The TodoService instance
    """
    description = get_description()
    priority = get_priority()

    try:
        todo = service.add_todo(description, priority)
        print(f"\nTodo added successfully! ID: {todo.id}, Priority: {todo.priority}")
    except ValueError as e:
        print(f"\nError: {str(e)}")


def handle_view_todos(service: TodoService) -> None:
    """Handle the view todos operation.

    Args:
        service: The TodoService instance
    """
    todos = service.get_all_todos()
    print(f"\n{Colors.BOLD}===== Your Todos ====={Colors.ENDC}")
    display_todo_table(todos)

    if todos:
        total, complete, incomplete = service.get_stats()
        print(f"\nTotal: {total} todos ({complete} complete, {incomplete} incomplete)")


def handle_update_todo(service: TodoService) -> None:
    """Handle the update todo operation.

    Args:
        service: The TodoService instance
    """
    todo_id = get_todo_id("Enter todo ID to update: ")

    if todo_id is None:
        print("\nError: Please enter a valid number.")
        return

    # Check if todo exists first
    if service.get_todo(todo_id) is None:
        print(f"\nError: Todo with ID {todo_id} not found.")
        return

    description = input("Enter new description: ")

    try:
        result = service.update_todo(todo_id, description)
        if result:
            print(f"\nTodo {todo_id} updated successfully!")
    except ValueError:
        print("\nError: Description cannot be empty.")


def handle_delete_todo(service: TodoService) -> None:
    """Handle the delete todo operation.

    Args:
        service: The TodoService instance
    """
    todo_id = get_todo_id("Enter todo ID to delete: ")

    if todo_id is None:
        print("\nError: Please enter a valid number.")
        return

    if service.delete_todo(todo_id):
        print(f"\nTodo {todo_id} deleted successfully!")
    else:
        print(f"\nError: Todo with ID {todo_id} not found.")


def handle_search_filter_tasks(service: TodoService) -> None:
    """Handle the search/filter tasks operation.

    Args:
        service: The TodoService instance
    """
    print("\nSearch/Filter Options:")
    print("1. Search by keyword")
    print("2. Filter by status (Completed)")
    print("3. Filter by status (Pending)")

    choice = input("Choose an option (1-3): ").strip()

    if choice == "1":
        keyword = input("Enter keyword to search for: ").strip()
        if keyword:
            results = service.search_todos(keyword)
            print(f"\n{Colors.BOLD}Search results for '{keyword}':{Colors.ENDC}")
            display_todo_table(results)
        else:
            print("\nKeyword cannot be empty.")

    elif choice == "2":
        completed_todos = service.filter_by_status(True)
        print(f"\n{Colors.BOLD}Completed tasks:{Colors.ENDC}")
        display_todo_table(completed_todos)

    elif choice == "3":
        pending_todos = service.filter_by_status(False)
        print(f"\n{Colors.BOLD}Pending tasks:{Colors.ENDC}")
        display_todo_table(pending_todos)

    else:
        print("\nInvalid choice. Please enter 1, 2, or 3.")


def handle_mark_complete(service: TodoService) -> None:
    """Handle the mark complete operation.

    Args:
        service: The TodoService instance
    """
    todo_id = get_todo_id("Enter todo ID to mark complete: ")

    if todo_id is None:
        print("\nError: Please enter a valid number.")
        return

    # Check if already complete
    is_complete = service.is_complete(todo_id)

    if is_complete is None:
        print(f"\nError: Todo with ID {todo_id} not found.")
        return

    if is_complete:
        print(f"\nTodo {todo_id} is already complete.")
        return

    service.mark_complete(todo_id)
    print(f"\nTodo {todo_id} marked as complete!")


def handle_exit() -> None:
    """Handle the exit operation."""
    print("\nGoodbye! Your todos have not been saved.")


def handle_invalid_choice() -> None:
    """Handle an invalid menu choice."""
    print("\nInvalid choice. Please enter a number between 1 and 7.")
