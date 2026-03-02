import sqlite3
conn = sqlite3.connect('database.db')
cursor = conn.cursor()
# Update single row
cursor.execute('''
UPDATE users
SET age = ?
WHERE id = ?
''', (26, 1))
# Update multiple rows
cursor.execute('''
UPDATE users
SET age = age + 1
WHERE age < 30
''')
# Get number of affected rows
print(f"Rows affected: {cursor.rowcount}")
conn.commit()
conn.close()