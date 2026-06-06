import sqlite3
import os
from config.settings import ADMIN_ID

if not ADMIN_ID:
    raise Exception("❌ ADMIN_ID is not set in .env")

ADMIN_ID=int(ADMIN_ID)
def save_notification(user_id,message):
    conn=sqlite3.connect("database/users.db")
    cur=conn.cursor()
    cur.execute("""
        INSERT INTO notifications(user_id,message)
        VALUES(?,?)
    """,(user_id,message))
    conn.commit()
    conn.close()

def get_notifications(user_id):
    conn=sqlite3.connect("database/users.db")
    cur=conn.cursor()
    cur.execute("""
        SELECT id,message,is_pinned,is_read,created_at
        FROM notifications
        WHERE user_id=?
        ORDER BY is_pinned DESC,id DESC
    """,(user_id,))
    data=cur.fetchall()
    conn.close()
    return data

def mark_as_read(notif_id):
    conn=sqlite3.connect("database/users.db")
    cur=conn.cursor()
    cur.execute("""UPDATE notifications SET is_read=1 WHERE id=?""",(notif_id,))
    conn.commit()
    conn.close()

def add_notification(user_id,message,type="info",is_pinned=0):
    conn=sqlite3.connect("database/users.db")
    cur=conn.cursor()
    cur.execute("""
        INSERT INTO notifications(user_id,message,type,is_pinned)
        VALUES(?,?,?,?)
    """,(user_id,message,type,is_pinned))
    conn.commit()
    conn.close()

def add_broadcast(users,message,type="info",is_pinned=0):
    conn=sqlite3.connect("database/users.db")
    cur=conn.cursor()
    for u in users:
        cur.execute("""
            INSERT INTO notifications(user_id,message,type,is_pinned)
            VALUES(?,?,?,?)
        """,(u[0],message,type,is_pinned))
    conn.commit()
    conn.close()
