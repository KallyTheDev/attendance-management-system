import mysql.connector
from mysql.connector import Error


def connect_db():
    try:
        connection = mysql.connector.connect(
            host="127.0.0.1",
            port=3306,
            user="root",
            password="",
            database="attendance_system",
            connection_timeout=5,
            use_pure=True
        )

        if connection.is_connected():
            return connection

        return None

    except Error as e:
        print("Database connection error:", e)
        return None