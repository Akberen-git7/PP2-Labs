import psycopg2
from config import DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT


def get_connection():
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT
        )
        return conn

    except Exception as e:
        # Қате кодировкасын түзету (Windows үшін)
        try:
            error_message = str(e).encode('cp1251').decode('cp866')
        except:
            error_message = str(e)

        print(f"Ошибка подключения к PostgreSQL: {error_message}")
        return None