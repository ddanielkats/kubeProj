import psycopg2
import os

from streamlit import user

#LOAD POSTGRES ENV VARIABLES
use_db = True
env = {}
try:
    env = {
        "dbname":os.environ['dbname'],
        "user": os.environ['user'],
        "host": os.environ['host'],
        "password": os.environ['password'],
        "port": os.environ['port'],
        "use_db": os.environ['use_db']
    }
except KeyError as err:
    print("errorrrr -------->", err)
    use_db = False

if not env or env["use_db"] != "True":
    use_db = False
    print("----------use DB is False, not saving-------------")




def log(session_dict):
    print("logging")
    print("---------------------")
    print("env: \n",  env)
    print("session_dict:   \n", session_dict)
    print("---------------------")
    if not use_db:
        return
        
    try:
        with psycopg2.connect(dbname=env["dbname"], user=env["user"], host = "10.96.92.26", password=env["password"], port = env["port"] )  as conn:
            with conn.cursor() as cursor:
                print("connected")
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS
                    logs ( name TEXT);
                """) 

                cursor.execute("""
                    INSERT INTO logs (name)
                    VALUES (%s)
                """, (repr(session_dict), ))

                cursor.execute("SELECT * FROM logs")
                print(cursor.fetchone()) 
                conn.commit()
    except psycopg2.Error as err:
        print("------------error connecting to db:------------")
        print(err)       


