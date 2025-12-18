import pandas as pd
import sqlite3
conn = sqlite3.connect('attendance.db')
df = pd.read_sql("SELECT * FROM attendance", conn)
df.to_excel('attendance_report.xlsx', index=False)
conn.close()
print("Excel exported successfully")