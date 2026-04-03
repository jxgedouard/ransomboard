import sqlite3

def insert_posts(posts):
    conn = sqlite3.connect("ransomboard.db")
    cursor = conn.cursor()
    for elem in posts:
        request = "INSERT OR IGNORE INTO posts (post_title, group_name, discovered) VALUES (?, ?, ?)"
        cursor.execute(request, (elem['post_title'], elem['group_name'], elem['discovered']))
    conn.commit()
    conn.close()

def insert_groups(groups):
    conn = sqlite3.connect("ransomboard.db")
    cursor = conn.cursor()
    for elem in groups:
        request = "INSERT OR IGNORE INTO groups (name, meta) VALUES (?, ?)"
        cursor.execute(request, (elem['name'], elem['meta']))
    conn.commit()
    conn.close()