from flask import request
import sqlite3

def get_posts(group=None, limit=None):
    conn = sqlite3.connect("ransomboard.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    query = "SELECT * FROM posts"
    params = []
    if group:
        query += " WHERE group_name = ?"
        params.append(group)
    
    query += " ORDER BY discovered DESC"

    if limit:
        query += " LIMIT ?"
        params.append(limit)

    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_recent_posts(limit=20):
    conn = sqlite3.connect("ransomboard.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    query = "SELECT * FROM posts ORDER BY discovered DESC LIMIT ?;"
    cursor.execute(query, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows] 
    
