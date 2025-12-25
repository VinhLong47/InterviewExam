import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="103.90.225.213",
        user="remote_user",
        password="123456789",
        database="forest_db"
    )