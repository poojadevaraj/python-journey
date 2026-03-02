import sqlite3
conn = sqlite3.connect('database.db')
cursor = conn.cursor()
# Delete specific row
cursor.execute('DELETE FROM users WHERE id = ?', (1,))
# Delete with condition
cursor.execute('DELETE FROM users WHERE age < 18')
# Delete all rows (keep table structure)
cursor.execute('DELETE FROM users')
print(f"Rows deleted: {cursor.rowcount}")
conn.commit()
conn.close()