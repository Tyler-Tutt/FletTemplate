import sqlite3

# The name of the file that will be created in your folder
DB_NAME = "grocery_app.db"

def get_connection():
    # check_same_thread=False is important for Flet web apps where multiple users 
    # might be accessing the database at the same time.
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def create_tables():
    """Runs when the app starts to ensure our table exists."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS groceries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            is_completed BOOLEAN NOT NULL DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

def add_item(name):
    """Saves a new item to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO groceries (name) VALUES (?)', (name,))
    conn.commit()
    conn.close()

def get_items():
    """Fetches all items from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, name, is_completed FROM groceries')
    items = cursor.fetchall()
    conn.close()
    return items

def delete_item(item_id):
    """Deletes an item from the database by its ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM groceries WHERE id = ?', (item_id,))
    conn.commit()
    conn.close()