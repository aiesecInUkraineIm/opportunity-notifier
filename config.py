from dotenv import load_dotenv
import os

load_dotenv()

#Токен бота
BOT_TOKEN = os.getenv("BOT_TOKEN")

#Параматри для підключення до БД
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")

#Параматри для підключення до БД на хості
DB_NAME_H = os.getenv("DB_NAME_H")
DB_USER_H = os.getenv("DB_USER_H")
DB_PASSWORD_H = os.getenv("DB_PASSWORD_H")
DB_HOST_H = os.getenv("DB_HOST_H")
DB_PORT_H = os.getenv("DB_PORT_H")