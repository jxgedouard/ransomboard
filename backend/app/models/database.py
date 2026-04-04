import sqlite3

def init_db():
    conn = sqlite3.connect("ransomboard.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS posts (id INTEGER PRIMARY KEY AUTOINCREMENT, post_title VARCHAR, group_name VARCHAR, discovered VARCHAR, UNIQUE(post_title, group_name));")
    cursor.execute("CREATE TABLE IF NOT EXISTS groups (id INTEGER PRIMARY KEY AUTOINCREMENT, name VARCHAR UNIQUE, meta VARCHAR);")
    conn.commit()
    conn.close()
