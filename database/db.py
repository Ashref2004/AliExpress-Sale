import sqlite3
from config import DATABASE_NAME


async def create_database():
    """Create database and tables if they don't exist"""
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subscribers (
        user_id INTEGER PRIMARY KEY,
        subscribed_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    conn.commit()
    conn.close()


async def subscribe_user(user_id):
    """Add user to subscribers"""
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    try:
        cursor.execute("INSERT OR IGNORE INTO subscribers (user_id) VALUES (?)", (user_id,))
        conn.commit()
        return True
    except Exception as e:
        print(f"Subscription error: {e}")
        return False
    finally:
        conn.close()


async def unsubscribe_user(user_id):
    """Remove user from subscribers"""
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    try:
        cursor.execute("DELETE FROM subscribers WHERE user_id = ?", (user_id,))
        conn.commit()
        return cursor.rowcount > 0
    except Exception as e:
        print(f"Unsubscription error: {e}")
        return False
    finally:
        conn.close()


async def is_user_subscribed(user_id):
    """Check if user is subscribed"""
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT 1 FROM subscribers WHERE user_id = ?", (user_id,))
        return cursor.fetchone() is not None
    except Exception as e:
        print(f"Subscription check error: {e}")
        return False
    finally:
        conn.close()


async def get_subscribed_users():
    """Get all subscribed users"""
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT user_id FROM subscribers")
        return [row[0] for row in cursor.fetchall()]
    except Exception as e:
        print(f"Get subscribers error: {e}")
        return []
    finally:
        conn.close()


create_database()