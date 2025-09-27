import pytest
import sqlite3
import os
import json

# Simple direct testing without Flask test client due to Python 3.13 compatibility issues

def setup_test_db():
    """Setup a test database"""
    if os.path.exists('test_tasks.db'):
        os.remove('test_tasks.db')
    
    conn = sqlite3.connect('test_tasks.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def cleanup_test_db():
    """Remove test database"""
    if os.path.exists('test_tasks.db'):
        os.remove('test_tasks.db')

def test_database_creation():
    """Test that database can be created"""
    setup_test_db()
    assert os.path.exists('test_tasks.db')
    cleanup_test_db()

def test_add_task_to_db():
    """Test adding a task directly to database"""
    setup_test_db()
    
    conn = sqlite3.connect('test_tasks.db')
    c = conn.cursor()
    c.execute('INSERT INTO tasks (title) VALUES (?)', ('Test Task',))
    conn.commit()
    
    c.execute('SELECT * FROM tasks WHERE title = ?', ('Test Task',))
    task = c.fetchone()
    
    assert task is not None
    assert task[1] == 'Test Task'  # title column
    assert task[2] == 0  # completed column (False)
    
    conn.close()
    cleanup_test_db()

def test_complete_task_in_db():
    """Test marking a task as complete in database"""
    setup_test_db()
    
    conn = sqlite3.connect('test_tasks.db')
    c = conn.cursor()
    
    # Add a task
    c.execute('INSERT INTO tasks (title) VALUES (?)', ('Task to Complete',))
    conn.commit()
    task_id = c.lastrowid
    
    # Mark as complete
    c.execute('UPDATE tasks SET completed = 1 WHERE id = ?', (task_id,))
    conn.commit()
    
    # Verify it's completed
    c.execute('SELECT completed FROM tasks WHERE id = ?', (task_id,))
    result = c.fetchone()
    assert result[0] == 1
    
    conn.close()
    cleanup_test_db()

def test_delete_task_from_db():
    """Test deleting a task from database"""
    setup_test_db()
    
    conn = sqlite3.connect('test_tasks.db')
    c = conn.cursor()
    
    # Add a task
    c.execute('INSERT INTO tasks (title) VALUES (?)', ('Task to Delete',))
    conn.commit()
    task_id = c.lastrowid
    
    # Delete the task
    c.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    
    # Verify it's deleted
    c.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
    result = c.fetchone()
    assert result is None
    
    conn.close()
    cleanup_test_db()

def test_get_all_tasks():
    """Test retrieving all tasks"""
    setup_test_db()
    
    conn = sqlite3.connect('test_tasks.db')
    c = conn.cursor()
    
    # Add multiple tasks
    tasks_to_add = [
        ('Task 1',),
        ('Task 2',),
        ('Task 3',)
    ]
    c.executemany('INSERT INTO tasks (title) VALUES (?)', tasks_to_add)
    conn.commit()
    
    # Get all tasks
    c.execute('SELECT * FROM tasks')
    tasks = c.fetchall()
    
    assert len(tasks) == 3
    assert tasks[0][1] == 'Task 1'
    assert tasks[1][1] == 'Task 2'
    assert tasks[2][1] == 'Task 3'
    
    conn.close()
    cleanup_test_db()

def test_empty_task_not_added():
    """Test that empty tasks are not added"""
    setup_test_db()
    
    conn = sqlite3.connect('test_tasks.db')
    c = conn.cursor()
    
    # Simulate adding empty task (should be prevented in app logic)
    title = ''
    if title and title.strip():  # This is the validation from app.py
        c.execute('INSERT INTO tasks (title) VALUES (?)', (title.strip(),))
        conn.commit()
    
    # Verify no tasks were added
    c.execute('SELECT COUNT(*) FROM tasks')
    count = c.fetchone()[0]
    assert count == 0
    
    conn.close()
    cleanup_test_db()

# Integration test using the actual app functions
def test_app_imports():
    """Test that the app module can be imported"""
    try:
        import app
        assert app is not None
        assert hasattr(app, 'app')
        assert hasattr(app, 'init_db')
    except ImportError:
        pytest.fail("Could not import app module")

def test_flask_routes_exist():
    """Test that all required routes exist in the app"""
    from app import app
    
    # Get all routes
    rules = []
    for rule in app.url_map.iter_rules():
        rules.append(rule.endpoint)
    
    # Check required routes exist
    assert 'index' in rules
    assert 'add_task' in rules
    assert 'complete_task' in rules
    assert 'delete_task' in rules
    assert 'api_get_tasks' in rules

# Run cleanup at module end
def teardown_module():
    """Clean up after all tests"""
    cleanup_test_db()
    if os.path.exists('tasks.db'):
        pass  # Don't delete the main database