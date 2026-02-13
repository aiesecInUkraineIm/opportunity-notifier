import psycopg2
from aiogram import Router, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

from DB import get_connection



router = Router()

def add_user_to_db(tg_id, tg_name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT tg_id FROM users WHERE tg_id = %s', (int(tg_id),))
    chech_id = cursor.fetchone()

    if chech_id is None:
        cursor.execute('INSERT INTO users (tg_id, tg_name) VALUES (%s, %s) ', (tg_id, tg_name))
        conn.commit()

    cursor.close()


@router.message(CommandStart())
async def start(message: types.Message):
    tg_id = message.from_user.id
    tg_name = message.from_user.first_name

    add_user_to_db(tg_id, tg_name)

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="▶️Почати подорож", callback_data="menu")],
    ])

    await  message.answer("Раді тебе бачити в боті від AIESEC Україна 💙\nГотовий(-а) до нових можливостей?", reply_markup=keyboard)

