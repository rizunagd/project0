# view_users.py
from database.database import get_connection

conn = get_connection()
cur = conn.cursor()
cur.execute("SELECT id, full_name, login, role, substr(password_hash, 1, 30) || '...' FROM user")
for row in cur.fetchall():
    print(row)
conn.close()