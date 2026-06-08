import sqlite3
import json

DB_NAME = "final_project.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn
    

def create_tables():
    conn = get_connection()
    conn.execute(
        """ CREATE TABLE IF NOT EXISTS USERS(
            ID INTEGER PRIMARY KEY AUTOINCREMENT ,
            name TEXT NOT NULL ,
            email TEXT UNIQUE NOT NULL ,
            role TEXT NOT NULL ,
            hashed_password TEXT NOT NULL
        )    
        """
    )

    conn.execute(
        """ CREATE TABLE IF NOT EXISTS BOOKS(
            ID INTEGER PRIMARY KEY AUTOINCREMENT ,
            title TEXT NOT NULL ,
            description TEXT NOT NULL ,
            summary TEXT ,
            sentiment TEXT ,
            difficulty_level TEXT ,
            target_audience TEXT ,
            key_themes TEXT ,
            rating_prediction REAL ,
            user_email TEXT NOT NULL
        )    
        """
    )
    conn.commit()
    conn.close()

def db_insert_user(name , email  ,hashed_password , role ="regular" ):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users(name ,email , role ,hashed_password ) VALUES (?, ?, ? ,?)", 
        (name ,email ,role ,hashed_password )

    )
    conn.commit()
    conn.close()


def db_get_user_by_email(email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "Select * FROM users WHERE email = ?" ,
        (email,)

    )
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def db_insert_book(title, description, summary, sentiment,
                   difficulty_level, target_audience,
                   key_themes, rating_prediction, user_email):
    conn = get_connection()
    cursor = conn.cursor()
    key_themes_str = json.dumps(key_themes)
    
    cursor.execute("""
        INSERT INTO BOOKS(title, description , summary , sentiment , 
        difficulty_level , target_audience ,key_themes , rating_prediction , user_email) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)                      
        """ ,
        (title , description ,summary ,
         sentiment ,difficulty_level ,target_audience ,
         key_themes_str , rating_prediction , user_email)
        )
    book = cursor.lastrowid
    conn.commit()
    conn.close()
    return book


def db_get_user_books(user_email):
    conn =get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM books WHERE user_email = ?",
        (user_email,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def db_get_all_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM BOOKS"

    )
    rows = cursor.fetchall()

    conn.close()
    return [dict(row) for  row in rows]    

def db_get_book(book_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM books WHERE id = ?",
        (book_id,)
    )

    row = cursor.fetchone()
    conn.close()

    if row:
        book = dict(row)

        book["key_themes"] = json.loads(
            book["key_themes"]
        )

        return book

    return None



