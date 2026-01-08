import sqlite3
from datetime import datetime

def init_db():
    """Initializes the database and creates the memories table if it doesn't exist."""
    conn = sqlite3.connect('memory_vault.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            story TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_memory(title, story):
    """Adds a new memory to the database."""
    conn = sqlite3.connect('memory_vault.db')
    c = conn.cursor()
    timestamp = datetime.now().strftime("%B %d, %Y at %I:%M %p")
    c.execute("INSERT INTO memories (title, story, timestamp) VALUES (?, ?, ?)", (title, story, timestamp))
    conn.commit()
    conn.close()

def get_all_memories():
    """Retrieves all memories from the database, newest first."""
    conn = sqlite3.connect('memory_vault.db')
    c = conn.cursor()
    c.execute("SELECT * FROM memories ORDER BY id DESC")
    memories = c.fetchall()
    conn.close()
    return memories

def get_memory(id):
    """Retrieves a single memory by its ID."""
    conn = sqlite3.connect('memory_vault.db')
    c = conn.cursor()
    c.execute("SELECT * FROM memories WHERE id=?", (id,))
    memory = c.fetchone()
    conn.close()
    return memory

def update_memory(id, title, story):
    """Updates an existing memory."""
    conn = sqlite3.connect('memory_vault.db')
    c = conn.cursor()
    c.execute("UPDATE memories SET title=?, story=? WHERE id=?", (title, story, id))
    conn.commit()
    conn.close()

def delete_memory(id):
    """Deletes a memory from the database."""
    conn = sqlite3.connect('memory_vault.db')
    c = conn.cursor()
    c.execute("DELETE FROM memories WHERE id=?", (id,))
    conn.commit()
    conn.close()
