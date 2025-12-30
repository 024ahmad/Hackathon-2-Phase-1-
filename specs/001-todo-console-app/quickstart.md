# Quickstart Guide: Todo Console App

## Prerequisites
- Python 3.13+
- UV package manager

## Setup Instructions

1. **Install UV (if not already installed)**:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. **Clone or create project**:
   ```bash
   uv init todo-console-app
   cd todo-console-app
   ```

3. **Set Python version**:
   ```bash
   uv python pin 3.13
   ```

4. **Create virtual environment**:
   ```bash
   uv venv
   ```

5. **Activate virtual environment**:
   ```bash
   # On Linux/macOS/WSL:
   source .venv/bin/activate

   # On Windows (PowerShell):
   .venv\Scripts\Activate.ps1

   # On Windows (CMD):
   .venv\Scripts\activate.bat
   ```

6. **Run the application**:
   ```bash
   uv run src/main.py
   ```

## Project Structure
```
todo-console-app/
├── src/
│   ├── __init__.py
│   ├── main.py          # Entry point, main menu loop
│   ├── task_manager.py  # Core task operations
│   └── ui.py            # Display and input utilities
├── specs/
│   └── 001-todo-console-app/
│       ├── spec.md
│       ├── plan.md
│       ├── research.md
│       ├── data-model.md
│       ├── quickstart.md
│       └── contracts/
├── .gitignore
├── .python-version
├── pyproject.toml
├── CLAUDE.md
├── README.md
└── constitution.md
```

## How to Use the Application

1. **Launch the app**: Run `uv run src/main.py`
2. **Select an option**: Enter the number of your choice (1-6)
3. **Follow prompts**: Enter requested information
4. **Return to menu**: After each operation, you'll return to the main menu

### Menu Options:
- **Option 1**: Add a new task with title and description
- **Option 2**: View all tasks in a formatted table
- **Option 3**: Update existing task details
- **Option 4**: Mark a task as complete/incomplete
- **Option 5**: Delete a task (with confirmation)
- **Option 6**: Exit the application

## Development Commands

### Running tests:
```bash
# Manual testing based on spec requirements
python -m pytest tests/  # When tests are implemented
```

### Running with debugging:
```bash
python -m pdb src/main.py
```

## Common Issues & Solutions

### Issue: "Command 'uv' not found"
**Solution**: Install UV package manager using the installation command above

### Issue: "Python 3.13 not found"
**Solution**: Install Python 3.13 or update the .python-version file

### Issue: "Module not found"
**Solution**: Ensure virtual environment is activated with `source .venv/bin/activate`