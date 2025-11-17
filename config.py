import psycopg2
from psycopg2 import Error
import sys

DB_HOST = "localhost"   
DB_NAME = "ct526" 
DB_USER = "administrator"   
DB_PASS = "admin1234"  
DB_PORT = "5432"      

def get_all_movies():
    connection = None
    cursor = None
    records = [] 

    try:
        connection = psycopg2.connect(
            user=DB_USER,
            password=DB_PASS,
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME
        )
        
        cursor = connection.cursor()
        
        cursor.execute("SELECT * FROM movie;")
        records = cursor.fetchall()
        
        return records 

    except (Exception, Error) as error:
        print("Database Error:", error)
        return [] 

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

if __name__ == '__main__':
    movies = get_all_movies()
    print("Fetched Movies:")
    for row in movies:
        print(row)