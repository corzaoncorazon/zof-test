import sqlite3
def lookup(name):
    conn = sqlite3.connect("app.db")
    q = "SELECT * FROM users WHERE name = '%s'" % name
    return conn.execute(q).fetchall()
x
