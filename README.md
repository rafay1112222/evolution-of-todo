# Alex's Productivity Suite

```
  /$$$$$$  /$$      /$$ /$$$$$$$   /$$$$$$  /$$      /$$ /$$$$$$$  /$$$$$$ 
 /$$__  $$| $$$    /$$$| $$__  $$ /$$__  $$| $$$    /$$$| $$__  $$|_  $$_/
| $$  \__/| $$$$  /$$$$| $$  \ $$| $$  \ $$| $$$$  /$$$$| $$  \ $$  | $$  
| $$      | $$ $$/$$ $$| $$$$$$$ | $$$$$$$$| $$ $$/$$ $$| $$$$$$$   | $$  
| $$      | $$  $$$| $$| $$__  $$| $$__  $$| $$  $$$| $$| $$__  $$  | $$  
| $$    $$| $$\  $ | $$| $$  \ $$| $$  | $$| $$\  $ | $$| $$  \ $$  | $$  
|  $$$$$$/| $$ \/  | $$| $$$$$$$/| $$  | $$| $$ \/  | $$| $$$$$$$/ /$$$$$$
 \______/ |__/     |__/|_______/ |__/  |__/|__/     |__/|_______/ |______/
```

A feature-rich, console-based productivity suite built with Python that helps you manage your tasks efficiently with advanced features like search, filtering, and priority management.

## Features

- **JSON Persistence**: All tasks are automatically saved to `data/tasks.json` and loaded on startup
- **Search & Filtering**: Search tasks by keyword or filter by completion status
- **Color-coded Priority System**: Tasks can be assigned High (red), Medium (yellow), or Low (blue) priority
- **Color-coded Status Display**: Green for completed tasks, red for pending tasks
- **Professional Table View**: Clean, formatted display of all tasks with proper alignment
- **In-Memory Operations**: Fast and efficient task management
- **Persistent Data**: Tasks remain saved between sessions

## How to Install

### Requirements
- Python 3.13+

### Optional Dependencies
- `colorama` (for better cross-platform color support): `pip install colorama`

### Installation
1. Clone the repository:
```bash
git clone <repository-url>
cd Hackathon_Two-main
```

2. Navigate to the project directory and run:
```bash
python -m src.main
```

## Usage

### Main Menu Options
1. **Add Todo**: Create a new task with description and priority level (High/Medium/Low)
2. **View Todos**: Display all tasks in a color-coded table format
3. **Update Todo**: Modify the description of an existing task
4. **Delete Todo**: Remove a task by its ID
5. **Search/Filter Tasks**: 
   - Search by keyword in task descriptions
   - Filter by completion status (Completed/Pending)
6. **Mark Complete**: Mark a task as completed
7. **Exit**: Close the application

### Examples

When adding a task, you'll be prompted for:
- Task description
- Priority level (1 for High, 2 for Medium, 3 for Low)

When viewing tasks, you'll see a table with columns:
- ID: Task identifier
- Status: [x] for completed, [ ] for pending (color-coded)
- Priority: High/Medium/Low (color-coded)
- Description: Task details

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Feel free to submit issues and enhancement requests through the repository.

## Author

Alex