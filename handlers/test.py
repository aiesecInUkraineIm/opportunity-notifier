from aiogram import Router, types
from aiogram.filters import Command
import psycopg2
from config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME

router = Router()

@router.message(Command("test"))
async def test(message: types.Message):
    await message.answer("Ось список всіх ЛК")

    conn = psycopg2.connect(host=DB_HOST,
                                port=DB_PORT,
                                user=DB_USER,
                                password=DB_PASSWORD,
                                database=DB_NAME,)
    cur = conn.cursor()

    cur.execute('select lc_name from "LCs"')
    rows = cur.fetchall()

    if not rows:
        await message.answer("У базі немає жодного LC.")
    else:
        lc_list = "\n".join(row[0] for row in rows)
        await message.answer(f"Список LC:\n{lc_list}")

    cur.close()
    conn.close()


