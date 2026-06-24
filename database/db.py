import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="rehab.gaho17",
        database="resume_screening"
    )

if __name__ == "__main__":
    conn = get_connection()

    if conn.is_connected():
        print("Database Connected Successfully")

    conn.close()