import mysql.connector
def new_connection():
    db = mysql.connector.connect(
        host="localhost",
        user="adonais1_admin",
        password="Adonai1816",
        database="adonais1_sms"
    )
    return db

def new_connections(db):
    db = mysql.connector.connect(
        host="localhost",
        user="adonais1_admin",
        password="Adonai1816",
        database=db
    )
    return db