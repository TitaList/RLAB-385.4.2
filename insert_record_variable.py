import mysql.connector as mydbconnection
from mysql.connector import Error

def connect():
    conn = None
    try:
        # 1. Establish connection
        conn = mydbconnection.connect(
            host='localhost', # Added host
            database='classicmodels', 
            user='root', 
            password='Tamushta000***' # Replace with your actual password
        )

        # 2. Perform SQL Operations
        if conn.is_connected():
            print("Successfully connected to the database")
            
            # Create a cursor object
            cursor = conn.cursor()
            
            # Execute a sample query
            cursor.execute("SELECT * FROM employees LIMIT 5;")

            # 3. Return Results (get results from sql)
            rows = cursor.fetchall()
            for row in rows:
                print(row)

    except Error as e:
        print(f"Error: {e}")

    finally:
        # 4. Close our connection
        if conn is not None and conn.is_connected():
            cursor.close()
            conn.close()
            print("MySQL connection is closed")

# Run the function
if __name__ == "__main__":
    connect()