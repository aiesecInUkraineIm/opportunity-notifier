import psycopg2
from psycopg2 import OperationalError
from config import DB_HOST_H, DB_PORT_H, DB_USER_H, DB_PASSWORD_H, DB_NAME_H

def get_connection():
    try:
        conn = psycopg2.connect(
            host=DB_HOST_H,
            port=DB_PORT_H,
            user=DB_USER_H,
            password=DB_PASSWORD_H,
            dbname=DB_NAME_H
        )
        return conn
    except OperationalError as e:
        print("Помилка підключення до БД:", e)
        return None

def execute_query(query, params=None):
    conn = get_connection()
    if conn is None:
        return None
    try:
        with conn:
            with conn.cursor() as cursor:
                cursor.execute(query, params)
                if cursor.description:
                    return cursor.fetchall()
    except OperationalError:
        # Якщо з’єднання закрите під час запиту — пробуємо ще раз
        conn = get_connection()
        if conn:
            with conn:
                with conn.cursor() as cursor:
                    cursor.execute(query, params)
                    if cursor.description:
                        return cursor.fetchall()
    finally:
        conn.close()
