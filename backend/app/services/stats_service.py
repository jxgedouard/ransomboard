import sqlite3

def get_stats():
    conn = sqlite3.connect("ransomboard.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    total_posts = cursor.execute("SELECT COUNT(*) FROM posts;")
    row = cursor.fetchone()
    total_posts = row[0]
    total_groups = cursor.execute("SELECT COUNT(DISTINCT group_name) FROM posts;")
    row = cursor.fetchone()
    total_groups = row[0]
    most_activate_group = cursor.execute("SELECT group_name, COUNT(*) as count FROM posts GROUP BY group_name ORDER BY count DESC LIMIT 1;")
    row = cursor.fetchone()
    most_activate_group = row[0]
    post_last_30_days = cursor.execute("SELECT COUNT(*) FROM posts WHERE discovered >= date('now', '-30 days');")
    row = cursor.fetchone()
    post_last_30_days = row[0]
    conn.close()
    return {"total_posts" : total_posts, "total_groups" : total_groups, "most_activate_group" : most_activate_group, "post_last_30_days" : post_last_30_days}

def get_timeline():
    conn = sqlite3.connect("ransomboard.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    query = "SELECT strftime('%Y-%m', discovered) as month, COUNT(*) as count FROM posts GROUP BY month ORDER BY month ASC;"
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]
