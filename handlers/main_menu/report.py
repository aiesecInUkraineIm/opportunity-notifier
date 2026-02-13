from time import sleep
from aiogram import types, Router, F
import psycopg2, datetime
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from DB import get_connection


router = Router()

class ReportForm(StatesGroup):
    waiting_for_report = State()



@router.callback_query(lambda c: c.data == "report")
async def report(callback_query: types.CallbackQuery, state: FSMContext):
    await callback_query.message.delete()
    msg_bot = await callback_query.message.answer("⚠️Опишіть повідомленням проблему, з якою зіштовхнулись:")
    await state.update_data(bot_msg_id=msg_bot.message_id)
    await state.set_state(ReportForm.waiting_for_report)


@router.message(ReportForm.waiting_for_report, F.text)
async def message_handler(message: types.Message, state: FSMContext):

    conn = get_connection()
    cursor = conn.cursor()

    data = await state.get_data()
    bot_msg_id = data.get("bot_msg_id")
    if bot_msg_id:
        await message.bot.delete_message(chat_id=message.chat.id, message_id=bot_msg_id)


    report_text = message.text
    tg_id = message.from_user.id

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🏠Головне меню", callback_data="menu")],
    ])

    try:
        cursor.execute('INSERT INTO reports (tg_id, problem_text, report_time) VALUES (%s, %s, %s)',
                       (tg_id, report_text, datetime.datetime.now(datetime.timezone.utc)))
        conn.commit()

        msg2=await message.answer("✅Дякуємо! Ваше повідомлення успішно надіслано.", reply_markup=keyboard)
    except psycopg2.Error as e:
        msg2=await message.answer("❗Виникла помилка, спробуйте пізніше", reply_markup=keyboard)
    finally:
        await message.delete()
        cursor.close()
        await state.clear()
