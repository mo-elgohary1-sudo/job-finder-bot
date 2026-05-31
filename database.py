"""
Job Finder Bot - Database Module
Handles user data and preferences storage
"""

import sqlite3
from datetime import datetime
from config import DATABASE_PATH

def init_db():
    """Initialize the database with required tables"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            first_name TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_active BOOLEAN DEFAULT 1,
            notification_time TEXT DEFAULT '09:00'
        )
    ''')
    
    # User categories preferences
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            category_id TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id),
            UNIQUE(user_id, category_id)
        )
    ''')
    
    # Job listings (to avoid duplicates)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_id TEXT UNIQUE,
            title TEXT,
            company TEXT,
            location TEXT,
            url TEXT,
            source TEXT,
            category TEXT,
            posted_date TEXT,
            scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Sent jobs (to track what we sent to each user)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sent_jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            job_id TEXT,
            sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id),
            FOREIGN KEY (job_id) REFERENCES jobs(job_id),
            UNIQUE(user_id, job_id)
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized successfully")

def add_user(user_id, username=None, first_name=None):
    """Add a new user or update existing"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT OR REPLACE INTO users (user_id, username, first_name, is_active)
        VALUES (?, ?, ?, 1)
    ''', (user_id, username, first_name))
    
    conn.commit()
    conn.close()

def deactivate_user(user_id):
    """Deactivate a user (unsubscribe)"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET is_active = 0 WHERE user_id = ?', (user_id,))
    conn.commit()
    conn.close()

def reactivate_user(user_id):
    """Reactivate a user"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET is_active = 1 WHERE user_id = ?', (user_id,))
    conn.commit()
    conn.close()

def set_user_categories(user_id, category_ids):
    """Set user's preferred categories"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Remove existing preferences
    cursor.execute('DELETE FROM user_categories WHERE user_id = ?', (user_id,))
    
    # Add new preferences
    for cat_id in category_ids:
        cursor.execute('''
            INSERT INTO user_categories (user_id, category_id)
            VALUES (?, ?)
        ''', (user_id, cat_id))
    
    conn.commit()
    conn.close()

def get_user_categories(user_id):
    """Get user's preferred categories"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT category_id FROM user_categories WHERE user_id = ?
    ''', (user_id,))
    results = cursor.fetchall()
    conn.close()
    return [r[0] for r in results]

def get_all_active_users():
    """Get all active users with their preferences"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT u.user_id, u.notification_time, GROUP_CONCAT(uc.category_id) as categories
        FROM users u
        LEFT JOIN user_categories uc ON u.user_id = uc.user_id
        WHERE u.is_active = 1
        GROUP BY u.user_id
    ''')
    results = cursor.fetchall()
    conn.close()
    return results

def add_job(job_data):
    """Add a new job listing"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT OR IGNORE INTO jobs (job_id, title, company, location, url, source, category, posted_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            job_data['job_id'],
            job_data['title'],
            job_data['company'],
            job_data['location'],
            job_data['url'],
            job_data['source'],
            job_data['category'],
            job_data.get('posted_date', '')
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"Error adding job: {e}")
        return False
    finally:
        conn.close()

def get_new_jobs_for_user(user_id, categories, limit=10):
    """Get new jobs matching user's categories that haven't been sent yet"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    placeholders = ','.join(['?'] * len(categories))
    
    cursor.execute(f'''
        SELECT j.* FROM jobs j
        WHERE j.category IN ({placeholders})
        AND j.job_id NOT IN (
            SELECT job_id FROM sent_jobs WHERE user_id = ?
        )
        ORDER BY j.scraped_at DESC
        LIMIT ?
    ''', categories + [user_id, limit])
    
    results = cursor.fetchall()
    conn.close()
    return results

def mark_jobs_as_sent(user_id, job_ids):
    """Mark jobs as sent to a user"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    for job_id in job_ids:
        cursor.execute('''
            INSERT OR IGNORE INTO sent_jobs (user_id, job_id)
            VALUES (?, ?)
        ''', (user_id, job_id))
    
    conn.commit()
    conn.close()

def get_user_count():
    """Get total active users count"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM users WHERE is_active = 1')
    count = cursor.fetchone()[0]
    conn.close()
    return count

def job_exists(job_id):
    """Check if a job already exists"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT 1 FROM jobs WHERE job_id = ?', (job_id,))
    exists = cursor.fetchone() is not None
    conn.close()
    return exists