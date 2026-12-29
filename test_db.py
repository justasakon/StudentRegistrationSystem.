
import pymysql

try:
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="sms1",
        port=3306
    )

    print("Successfully connected to MySQL!")

    conn.close()

except pymysql.MySQLError as e:
    print("Database connection failed:", e)
