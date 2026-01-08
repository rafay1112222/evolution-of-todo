import sys
import argparse
from typing import List
from ..services.todo_service import TodoService


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        description="In-Memory Console Todo Application",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Commands:
  add "description"     Add a new todo
  delete <id>          Delete a todo by ID
  update <id> "desc"   Update a todo's description
  list                 View all todos
  complete <id>        Mark a todo as complete
  incomplete <id>      Mark a todo as incomplete
        """
    )
    
    parser.add_argument(
        'command',
        nargs='?',
        choices=['add', 'delete', 'update', 'list', 'complete', 'incomplete'],
        help='Command to execute'
    )
    
    parser.add_argument(
        'args',
        nargs='*',
        help='Arguments for the command'
    )
    
    return parser


def handle_add(service: TodoService, args: List[str]) -> None:
    """Handle the add command."""
    if len(args) < 1:
        print("Error: Missing description for add command")
        print('Usage: add "description"')
        return
    
    description = " ".join(args)
    try:
        todo = service.add_todo(description)
        print(f"Added todo: {todo}")
    except ValueError as e:
        print(f"Error: {e}")


def handle_delete(service: TodoService, args: List[str]) -> None:
    """Handle the delete command."""
    if len(args) != 1:
        print("Error: Missing ID for delete command")
        print("Usage: delete <id>")
        return
    
    try:
        todo_id = int(args[0])
        if service.delete_todo(todo_id):
            print(f"Deleted todo with ID: {todo_id}")
        else:
            print(f"Todo with ID {todo_id} not found")
    except ValueError:
        print("Error: ID must be a number")


def handle_update(service: TodoService, args: List[str]) -> None:
    """Handle the update command."""
    if len(args) < 2:
        print("Error: Missing ID or description for update command")
        print("Usage: update <id> \"new description\"")
        return
    
    try:
        todo_id = int(args[0])
        new_description = " ".join(args[1:])
        
        result = service.update_todo(todo_id, new_description)
        if result:
            print(f"Updated todo: {result}")
        else:
            print(f"Todo with ID {todo_id} not found")
    except ValueError as e:
        print(f"Error: {e}")


def handle_list(service: TodoService, args: List[str]) -> None:
    """Handle the list command."""
    if args:
        print("Warning: List command takes no arguments")
    
    todos = service.get_all_todos()
    
    if not todos:
        print("No todos found.")
        return
    
    print("All Todos:")
    for todo in todos:
        print(f"  {todo}")


def handle_complete(service: TodoService, args: List[str]) -> None:
    """Handle the complete command."""
    if len(args) != 1:
        print("Error: Missing ID for complete command")
        print("Usage: complete <id>")
        return
    
    try:
        todo_id = int(args[0])
        if service.mark_complete(todo_id):
            print(f"Marked todo {todo_id} as complete")
        else:
            print(f"Todo with ID {todo_id} not found")
    except ValueError:
        print("Error: ID must be a number")


def handle_incomplete(service: TodoService, args: List[str]) -> None:
    """Handle the incomplete command."""
    if len(args) != 1:
        print("Error: Missing ID for incomplete command")
        print("Usage: incomplete <id>")
        return
    
    try:
        todo_id = int(args[0])
        if service.mark_incomplete(todo_id):
            print(f"Marked todo {todo_id} as incomplete")
        else:
            print(f"Todo with ID {todo_id} not found")
    except ValueError:
        print("Error: ID must be a number")


def main() -> None:
    """Main entry point for the CLI."""
    parser = create_parser()
    
    # If no arguments are provided, show help
    if len(sys.argv) == 1:
        parser.print_help()
        return
    
    args = parser.parse_args()
    
    # Initialize the service
    service = TodoService()
    
    # Handle commands
    if args.command == 'add':
        handle_add(service, args.args)
    elif args.command == 'delete':
        handle_delete(service, args.args)
    elif args.command == 'update':
        handle_update(service, args.args)
    elif args.command == 'list':
        handle_list(service, args.args)
    elif args.command == 'complete':
        handle_complete(service, args.args)
    elif args.command == 'incomplete':
        handle_incomplete(service, args.args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()