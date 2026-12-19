import psycopg2




with psycopg2.connect(
    dbname="myDB",user="postgres",host="0.0.0.0",password="secret",port="5432",) as conn:
        with conn.cursor() as cursor:

            cursor.execute("SELECT * FROM logs")
            print(cursor.fetchone()) 
            conn.commit()
             
