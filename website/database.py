import sqlite3

connect = sqlite3.connect('database.db')
cursor = connect.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS members (
    id INTEGER PRIMARY KEY,
    name TEXT
)"""
)


cursor.execute("""
CREATE TABLE IF NOT EXISTS member (
    id INTEGER PRIMARY KEY,
    member_id INTEGER,
    data TEXT
)"""
)


cursor.execute("""
CREATE TABLE IF NOT EXISTS message (
    id INTEGER PRIMARY KEY ,
    username TEXT,
    message TEXT
)"""
)

connect.commit() 
connect.close()


print("database")