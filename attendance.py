import sqlite3
from datetime import datetime, date




def check_in(emp_code):
    conn = sqlite3.connect('attendance.db')
    cur = conn.cursor()


    today = date.today().isoformat()
    time_now = datetime.now().strftime('%H:%M:%S')
    cur.execute("SELECT * FROM attendance WHERE emp_code=? AND date=?",
        (emp_code, today))
    record = cur.fetchone()
    if record is None:
        cur.execute("INSERT INTO attendance VALUES (NULL,?,?,?,?,?)",
        (emp_code, today, time_now, None, 'Present'))
        print('Check-in successful')
    else:
        print('Already checked in')
        conn.commit()
        conn.close()
def check_out(emp_code):
    conn = sqlite3.connect('attendance.db')
    cur = conn.cursor()
    today = date.today().isoformat()
    time_now = datetime.now().strftime('%H:%M:%S')
    cur.execute("UPDATE attendance SET check_out=? WHERE emp_code=? AND date=?",
        (time_now, emp_code, today))
    conn.commit()
    conn.close()
    print('Check-out successful')