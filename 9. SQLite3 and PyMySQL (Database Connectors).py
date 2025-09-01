#Write a Python program to connect to an SQLite3 database, create a table, insert data, and 
#fetch data.

import sqlite3

# 1. Connect to SQLite database (creates file if not exists)
conn = sqlite3.connect("my_database.db")

# 2. Create a cursor object
cursor = conn.cursor()

# 3. Create a table (if not exists)
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    grade TEXT
)
""")

# 4. Insert some data into the table
cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", ("Aman", 21, "A"))
cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", ("Riya", 20, "B"))
cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", ("Karan", 22, "A"))

# Commit changes (save data)
conn.commit()

# 5. Fetch all data from table
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

print("Student Records:")
for row in rows:
    print(row)

# 6. Close the connection
conn.close()
