import mysql.connector as mydbconnection
from mysql.connector import Error

def connect():
    conn = None
    try:
        # 1. Establish connection
        conn = mydbconnection.connect(
            host='localhost',
            database='classicmodels', 
            user='root', 
            password='Tamushta000***' # Use your actual password here
        )

        if conn.is_connected():
            cursor = conn.cursor()

            # 2. Perform SQL Operations
            myquery2 = "CREATE TABLE `laptop` (`Id` int(11) NOT NULL,\
                `Name` varchar(250) NOT NULL,\
                `Price` float NOT NULL,\
                `Purchase_date` date NOT NULL)"

            # Execute query
            cursor.execute(myquery2)
            print('✅ Table Success')

    except Error as e:
        print(f'❌ Error: {e}')

    finally:
        # 3. Close connection
        if conn is not None and conn.is_connected():
            cursor.close()
            conn.close()
            print("MySQL connection is closed")

if __name__ == '__main__':
    connect()