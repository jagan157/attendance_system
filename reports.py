import sqlite3
import pandas as pd 
def daily_report(date):
    conn = sqlite3.connect('attendance.db')
    df = pd.read_sql("SELECT * FROM attendance WHERE date=?", conn, params=(date,))
    conn.close()
    return df
def monthly_report(month):
    conn = sqlite3.connect('attendance.db')
    df = pd.read_sql(f"SELECT * FROM attendance WHERE date LIKE '{month}%'", conn)
    conn.close()
    return df
if __name__ == '__main__':
    print('1-Daily 2-Monthly')
    choice = input('Select: ')
    if choice == '1':
        d = input('Enter date (YYYY-MM-DD): ')
        print(daily_report(d))
    else:
        m = input('Enter month (YYYY-MM): ')
        print(monthly_report(m))