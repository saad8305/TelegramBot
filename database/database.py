import sqlite3
from datetime import datetime

DB_NAME="database/users.db"
#users table
def create_table():
    conn=sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER UNIQUE,
            first_name TEXT,
            username TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_user(telegram_id,first_name,username):
    conn=sqlite3.connect(DB_NAME)
    cursor=conn.cursor()
    cursor.execute("""
        INSERT OR IGNORE INTO users
        (telegram_id,first_name,username)
        VALUES(?,?,?)
    """,(telegram_id,first_name,username))
    conn.commit()
    conn.close()

def get_users_count():
    conn=sqlite3.connect(DB_NAME)
    cursor=conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    count=cursor.fetchone()[0]
    conn.close()
    return count

def get_all_users():
    conn=sqlite3.connect(DB_NAME)
    cursor=conn.cursor()
    cursor.execute("SELECT telegram_id FROM users")
    users=cursor.fetchall()
    conn.close()
    return users
#users tickets
def create_tickets_table():
    conn=sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            message TEXT,
            status TEXT DEFAULT 'open'
        )
    """)
    conn.commit()
    conn.close()

def create_ticket(user_id,message):
    conn=sqlite3.connect(DB_NAME)
    cursor=conn.cursor()
    cursor.execute("""
        INSERT INTO tickets(user_id,message)
        VALUES (?,?)
    """, (user_id,message))
    conn.commit()
    ticket_id=cursor.lastrowid
    conn.close()
    return ticket_id

def get_open_tickets():
    conn=sqlite3.connect(DB_NAME)
    cursor=conn.cursor()
    cursor.execute("""SELECT id, user_id,message FROM tickets WHERE status='open'""")
    data=cursor.fetchall()
    conn.close()
    return data

def close_ticket(ticket_id):
    conn=sqlite3.connect(DB_NAME)
    conn.execute("""UPDATE tickets SET status='closed' WHERE id=?""",(ticket_id,))
    conn.commit()
    conn.close()
#messages tickets
def create_ticket_messages_table():
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS ticket_messages(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_id INTEGER,
            sender_id INTEGER,
            sender_role TEXT,
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def add_ticket_message(ticket_id,sender_id,sender_role,message):
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    cur.execute("""
        INSERT INTO ticket_messages
        (ticket_id,sender_id,sender_role,message)
        VALUES (?,?,?,?)
    """,(ticket_id,sender_id,sender_role,message))
    conn.commit()
    conn.close()

def get_ticket_messages(ticket_id):
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    cur.execute("""
        SELECT sender_role,message,created_at
        FROM ticket_messages
        WHERE ticket_id=?
        ORDER BY id ASC
    """,(ticket_id,))
    data=cur.fetchall()
    conn.close()
    return data
#users inbox messages(not from buttons)
def create_messages_table():
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS messages(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def add_message(user_id,message):
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    cur.execute("""
        INSERT INTO messages(user_id,message)
        VALUES(?,?)
    """,(user_id,message))
    conn.commit()
    conn.close()

def get_last_messages(limit=25):
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    cur.execute("""
        SELECT user_id,message,created_at
        FROM messages
        ORDER BY id DESC
        LIMIT ?
    """,(limit,))
    data=cur.fetchall()
    conn.close()
    return data

def create_memory_table():
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS memory(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        role TEXT,
        message TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()
#profile
def create_profile_table():
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS profiles(
        user_id INTEGER PRIMARY KEY,
        name TEXT,
        interests TEXT,
        summary TEXT
    )
    """)
    conn.commit()
    conn.close()

def log_message(user_id,role):
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS stats(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            role TEXT,
            timestamp TEXT
        )
    """)
    cur.execute("""
        INSERT INTO stats(user_id,role,timestamp) VALUES(?,?,?)
    """,(user_id,role,datetime.now().isoformat()))
    conn.commit()
    conn.close()
#notif's
def create_notifications_table():
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS notifications(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            message TEXT,
            is_pinned INTEGER DEFAULT 0,
            is_read INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def add_broadcast(users,message,is_pinned=0):
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    for u in users:
        user_id=u[0]
        cur.execute("""
            INSERT INTO notifications(user_id,message,is_pinned) VALUES(?,?,?)
        """,(user_id, message, is_pinned))
    conn.commit()
    conn.close()