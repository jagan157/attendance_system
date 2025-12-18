import sqlite3


conn = sqlite3.connect('attendance.db')
cursor = conn.cursor()


# Employee Master Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS employees (
emp_id INTEGER PRIMARY KEY AUTOINCREMENT,
emp_code TEXT UNIQUE,
emp_name TEXT,
department TEXT,
designation TEXT,
biometric_id TEXT
)
''')


# Attendance Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS attendance (
id INTEGER PRIMARY KEY AUTOINCREMENT,
emp_code TEXT,
date TEXT,
check_in TEXT,
check_out TEXT,
status TEXT
)
''')


conn.commit()
conn.close()
print("Database created successfully")