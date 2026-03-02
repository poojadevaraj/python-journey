#Create your own context managers (for use with with statement):
#A context manager in Python is a construct that manages resources automatically

#without context manager
file = open("data.txt", "r")
content = file.read()
file.close()   # you must close manually


#with context manager
with open("data.txt", "r") as file:
    content = file.read()
# file is closed automatically

import sqlite3
# Automatically handles commit/rollback
with sqlite3.connect('database.db') as conn:
    cursor = conn.cursor()
cursor.execute('SELECT * FROM users')
results = cursor.fetchall()