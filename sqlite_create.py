import sqlite3
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Execute SQL
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL,
email TEXT UNIQUE NOT NULL,
age INTEGER
)
''')

# Insert single row
cursor.execute('''
INSERT INTO users (name, email, age)
VALUES (?, ?, ?)
''', ('Alice', 'alice@example.com', 25))
# Insert multiple rows
users = [
('Bob', 'bob@example.com', 30),
('Charlie', 'charlie@example.com', 35)
]
cursor.executemany('''
INSERT INTO users (name, email, age)
VALUES (?, ?, ?)
''', users)
# Get last inserted ID
last_id = cursor.lastrowid
print(f"Last inserted ID: {last_id}")
conn.commit()
conn.close()