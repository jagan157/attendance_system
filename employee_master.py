import sqlite3
def add_employee(code, name, dept, desig, bio_id):
    conn = sqlite3.connect('attendance.db')
    cur = conn.cursor()
    cur.execute("INSERT INTO employees VALUES (NULL,?,?,?,?,?)",
    (code, name, dept, desig, bio_id))
    conn.commit()
    conn.close()
add_employee('', '', '', '', '')