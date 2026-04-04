import sqlite3

def get_groups():
    conn = sqlite3.connect("ransomboard.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT g.name, g.meta, COUNT(p.id) as post_count FROM groups g LEFT JOIN posts p ON g.name = p.group_name GROUP BY g.name ORDER BY post_count DESC;")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]