# Task Manager Application

## Description
A simple yet functional task manager web application built with Flask and SQLite, featuring full CRUD operations for task management.

## Features
- ✅ Add new tasks
- ✅ Mark tasks as complete/incomplete
- ✅ Delete tasks
- ✅ Persistent storage with SQLite database
- ✅ Clean and responsive user interface
- ✅ RESTful API endpoint for tasks

## Technology Stack
- **Backend:** Python 3.13, Flask 2.3.0
- **Database:** SQLite3
- **Frontend:** HTML5, CSS3, Jinja2 Templates
- **Testing:** pytest 7.4.0

## Installation Instructions

### Prerequisites
- Python 3.13 or higher
- Git (optional)

### Setup Steps

1. **Clone/Download the project**
```bash
cd task-manager-flask
```

2. **Create virtual environment**
```bash
python -m venv venv
```

3. **Activate virtual environment**
- Windows:
```bash
venv\Scripts\activate
```
- Mac/Linux:
```bash
source venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Run the application**
```bash
python app.py
```

6. **Open browser**
Navigate to: http://127.0.0.1:5000

## Usage

### Web Interface
1. Enter a task in the input field
2. Click "Add Task" to create a new task
3. Click "✓ Complete" to mark a task as done
4. Click "↺ Undo" to mark a completed task as pending
5. Click "🗑 Delete" to remove a task (with confirmation)

### API Endpoint
- **GET /api/tasks** - Returns all tasks in JSON format

Example response:
```json
[
  {
    "id": 1,
    "title": "Complete assignment",
    "completed": false,
    "created_at": "2025-09-27 13:23:15"
  }
]
```

## Running Tests

Execute the test suite:
```bash
pytest test_app.py -v
```

## Project Structure
```
task-manager-flask/
│
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── test_app.py        # Unit tests
├── tasks.db           # SQLite database (auto-generated)
├── README.md          # Documentation
│
├── templates/
│   └── index.html     # Main page template
│
└── static/
    └── style.css      # Styling
```

## Development Notes

### Why SQLite Instead of SQLAlchemy?
Due to compatibility issues between SQLAlchemy and Python 3.13, we implemented a direct SQLite3 solution which:
- Reduces dependencies
- Improves performance
- Simplifies deployment
- Maintains full functionality

### Security Considerations
- Input validation on all forms
- SQL injection prevention through parameterized queries
- XSS protection via Jinja2 template escaping

## Future Enhancements
- User authentication system
- Task categories/tags
- Due dates and reminders
- Task priority levels
- Search functionality
- Export tasks to CSV/PDF

## Author
Created as part of the GitHub Copilot (Claude AI) Assignment

## License
Educational Project - Free to use and modify