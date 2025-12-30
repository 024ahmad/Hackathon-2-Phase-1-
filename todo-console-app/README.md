# Todo Console App

A simple, efficient, and user-friendly command-line todo manager built with Python.

## Features

- Add tasks with title and description
- View all tasks with status indicators
- Update existing task details
- Mark tasks as complete/incomplete
- Delete tasks with confirmation
- Menu-driven interface
- Input validation and error handling

## Prerequisites

- Python 3.13+
- UV package manager

## Setup

1. Install UV (if not already installed):
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Clone or download the project

3. Navigate to the project directory:
   ```bash
   cd todo-console-app
   ```

4. Create virtual environment:
   ```bash
   uv venv
   ```

5. Activate virtual environment:
   ```bash
   # On Linux/macOS/WSL:
   source .venv/bin/activate

   # On Windows (PowerShell):
   .venv\Scripts\Activate.ps1

   # On Windows (CMD):
   .venv\Scripts\activate.bat
   ```

## Usage

1. Run the application:
   ```bash
   cd src
   python main.py
   ```

2. Follow the on-screen menu options:
   - 1. Add Task
   - 2. View Tasks
   - 3. Update Task
   - 4. Mark Complete/Incomplete
   - 5. Delete Task
   - 6. Exit

## Project Structure

```
todo-console-app/
├── src/
│   ├── __init__.py
│   ├── main.py          # Entry point, main menu loop
│   ├── task_manager.py  # Core task operations
│   └── ui.py            # Display and input utilities
├── .gitignore
├── .venv/              # Virtual environment (excluded from Git)
├── README.md
└── pyproject.toml
```

## Development

The application follows a three-layer architecture:
- **Data Layer** (`task_manager.py`): Task storage and operations
- **Presentation Layer** (`ui.py`): User interface and input handling
- **Application Layer** (`main.py`): Menu routing and application logic

## Error Handling

The application includes comprehensive error handling:
- Input validation for all user inputs
- Proper error messages for invalid operations
- Graceful handling of edge cases
- Confirmation prompts for destructive operations

## License

This project is part of a learning exercise and is provided as-is for educational purposes.