import sqlite3
conn = sqlite3.connect('database.db')
cursor = conn.cursor()
# Fetch all rows
cursor.execute('SELECT * FROM users')
all_users = cursor.fetchall()
for user in all_users:
    print(user) # Tuple: (id, name, email, age)
# Fetch one row
cursor.execute('SELECT * FROM users WHERE id = ?', (1,))
user = cursor.fetchone()
print(user)
# Fetch limited rows
cursor.execute('SELECT * FROM users LIMIT 5')
users = cursor.fetchmany(5)
# Fetch with condition
cursor.execute('SELECT * FROM users WHERE age > ?', (25,))
older_users = cursor.fetchall()
conn.close()