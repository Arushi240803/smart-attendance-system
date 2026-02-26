import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Arushi@240803",
        database="attendance_db"
        
    )
