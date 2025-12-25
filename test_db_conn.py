import mysql.connector

try:
    conn = mysql.connector.connect(
        host="103.90.225.213",
        user="remote_user",
        password="123456789",
        database="forest_db"
    )
    print("MySQL connected successfully")

    cursor = conn.cursor()
    cursor.execute("SELECT 1")
    print("Query executed successfully")

    conn.close()
except Exception as e:
    print("Connection failed:", e)
