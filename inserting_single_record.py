# Import libraries
import mysql.connector as mydbconnection
from mysql.connector import Error

def connect():
    conn = None

    try:
        # Establish connection
        conn = mydbconnection.connect(
            host='localhost', # Ensure host is included
            database='usersdb',
            user='root',
            password='Tamushta000***' # Use your actual password
        )
        print('🎉 Connected to SQL DB')

        cursor = conn.cursor()

        # --- STEP 1: CREATE THE TABLE IF IT DOESN'T EXIST ---
        create_table_query = """
        CREATE TABLE IF NOT EXISTS laptop (
            Id INT(11) NOT NULL,
            Name VARCHAR(250) NOT NULL,
            Price FLOAT NOT NULL,
            Purchase_date DATE NOT NULL,
            PRIMARY KEY (Id)
        )"""
        cursor.execute(create_table_query)
        print("✅ Laptop Table is ready")

        # --- STEP 2: INSERT THE RECORD ---
        mySql_insert_query = """INSERT INTO laptop (Id, Name, Price, Purchase_date) 
                             VALUES (23, 'Alienware', 5000, '2017-08-13')"""
        
        # Execute query
        cursor.execute(mySql_insert_query)

        # Commit changes to DB (Crucial for INSERT/UPDATE)
        conn.commit()
        print(cursor.rowcount, "✅ Record inserted successfully into Laptop Table")

        cursor.close()

    except Error as e:
        print(f'❌ Error: {e}')

    finally:
        # Close Connection
        if conn is not None and conn.is_connected():
            conn.close()
            print('🛑 Db connection closed')

if __name__ == '__main__':
    connect()
    

