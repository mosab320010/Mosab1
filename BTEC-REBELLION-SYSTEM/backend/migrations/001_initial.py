"""Initial database migration"""

def migrate():
    import sqlite3
    
    conn = sqlite3.connect('btec_rebel.db')
    c = conn.cursor()
    
    # Create initial tables
    c.execute('''CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        grade TEXT,
        evaluator_token TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS audit_log(
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        action TEXT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS users(
        email TEXT PRIMARY KEY,
        password TEXT NOT NULL,
        role TEXT NOT NULL)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_name TEXT NOT NULL,
        task_content TEXT NOT NULL,
        criteria TEXT NOT NULL,
        feedback TEXT,
        approved BOOLEAN DEFAULT 0,
        evaluator_email TEXT)''')
    
    conn.commit()
    conn.close()
    
    print("Migration 001 completed successfully")


if __name__ == '__main__':
    migrate()
