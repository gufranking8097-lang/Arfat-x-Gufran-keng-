# Minimal stub so the bot can run without the full cloud stack
import sqlite3
import os

SQLITE_PATH = os.environ.get('SQLITE_PATH', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bot_data.db'))

class DatabaseError(Exception):
    pass

def backend_name():
    return 'sqlite'

def db_connect():
    conn = sqlite3.connect(SQLITE_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_schema(verbose=False):
    conn = db_connect()
    c = conn.cursor()
    tables = [
        '''CREATE TABLE IF NOT EXISTS admins (
            user_id INTEGER PRIMARY KEY, added_by INTEGER, added_date TEXT)''',
        '''CREATE TABLE IF NOT EXISTS subscriptions (
            user_id INTEGER PRIMARY KEY, expiry TEXT)''',
        '''CREATE TABLE IF NOT EXISTS user_files (
            user_id INTEGER, file_name TEXT, file_type TEXT)''',
        '''CREATE TABLE IF NOT EXISTS active_users (
            user_id INTEGER PRIMARY KEY, join_date TEXT, last_seen TEXT)''',
        '''CREATE TABLE IF NOT EXISTS banned_users (
            user_id INTEGER PRIMARY KEY, reason TEXT, banned_by INTEGER, ban_date TEXT)''',
        '''CREATE TABLE IF NOT EXISTS user_limits (
            user_id INTEGER PRIMARY KEY, file_limit INTEGER, set_by INTEGER, set_date TEXT)''',
        '''CREATE TABLE IF NOT EXISTS mandatory_channels (
            channel_id TEXT PRIMARY KEY, channel_username TEXT, channel_name TEXT,
            added_by INTEGER, added_date TEXT)''',
        '''CREATE TABLE IF NOT EXISTS bot_settings (
            setting_key TEXT PRIMARY KEY, setting_value TEXT)''',
        '''CREATE TABLE IF NOT EXISTS install_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER,
            module_name TEXT, package_name TEXT, status TEXT, install_date TEXT)''',
    ]
    for t in tables:
        c.execute(t)
    conn.commit()
    conn.close()
    if verbose:
        print('[persistence] schema ready ->', SQLITE_PATH)
