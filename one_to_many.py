import sqlite3
conn = sqlite3.connect('blob.db')
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS authors(
        id  INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
''')
cursor.execute('''
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        content TEXT,
        author_id INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (author_id) REFERENCES authors(id)
    )
''')

cursor.execute('INSERT INTO posts (title,content,author_id) VALUES (?,?,?)',('testtitle','testcontent',1))

# cursor.execute('DELETE FROM posts WHERE title = ?', ('testtitle',))

cursor.execute('''
    SELECT posts.title,posts.content,authors.name 
    FROM posts 
    join authors ON posts.author_id = authors.id
''')

for post in cursor.fetchall():
    print(f"{post[0]} by {post[2]}")

conn.commit()
conn.close()