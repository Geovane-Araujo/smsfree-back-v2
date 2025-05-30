import os

import mysql.connector
from dotenv import load_dotenv


def new_connection():

    load_dotenv()
    try:
        connection = mysql.connector.connect(
            host=os.environ['DATABASE_HOST'],
            user=os.environ['DATABASE_USER'],
            password=os.environ['DATABASE_PASSWORD'],
            database=os.environ['DATABASE_NAME']
        )

        if connection.is_connected():
            print("Conexão com MySQL estabelecida!")
            return connection

    except Exception as e:
        print(f"Erro ao conectar ao MySQL: {e}")
        return None