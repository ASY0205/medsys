import os
import sqlite3

try:
    import psycopg2
    from psycopg2.extras import RealDictCursor
    psycopg2_error = None
except ImportError as e:
    psycopg2 = None
    psycopg2_error = str(e)

# Support Render.com PostgreSQL URL format
DATABASE_URL = os.environ.get('DATABASE_URL')
if DATABASE_URL and DATABASE_URL.startswith("postgres"):
    if "sslmode=" not in DATABASE_URL:
        separator = "&" if "?" in DATABASE_URL else "?"
        DATABASE_URL += f"{separator}sslmode=require"

def is_postgres():
    return DATABASE_URL and DATABASE_URL.startswith('postgres')

def get_db_connection():
    if is_postgres():
        if psycopg2 is None:
            raise ImportError(f"psycopg2 failed to import but DATABASE_URL is set. Detail: {psycopg2_error}")
        conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
        return conn
    else:
        conn = sqlite3.connect('database.db')
        conn.row_factory = sqlite3.Row
        return conn

def execute_query(conn, query, params=(), fetch_mode=None, return_id=False):
    """
    Helper to execute standard queries across SQLite and PostgreSQL.
    fetch_mode can be 'all', 'one', or None
    """
    is_pg = is_postgres()
    
    if is_pg:
        # PostgreSQL uses %s instead of ?
        pg_query = query.replace('?', '%s')
        if return_id:
            pg_query += " RETURNING id"
        
        cursor = conn.cursor()
        cursor.execute(pg_query, params)
        
        if return_id:
            row = cursor.fetchone()
            return row['id'] if row else None
            
        if fetch_mode == 'all':
            return cursor.fetchall()
        elif fetch_mode == 'one':
            return cursor.fetchone()
        return cursor
        
    else:
        # SQLite
        cursor = conn.cursor()
        cursor.execute(query, params)
        
        if return_id:
            return cursor.lastrowid
            
        if fetch_mode == 'all':
            return cursor.fetchall()
        elif fetch_mode == 'one':
            return cursor.fetchone()
        return cursor
