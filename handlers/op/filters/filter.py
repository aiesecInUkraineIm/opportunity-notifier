from aiogram import types, Router, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from DB import get_connection

router = Router()

@router.callback_query(F.data.startswith("filter_keyboard:"))
async def filter_keyboard(callback: types.CallbackQuery):
    await callback.message.delete()

    conn = get_connection()
    cursor = conn.cursor()

    filter_type = callback.data.split(":")[1]

    cursor.execute(f"SELECT * FROM {filter_type}")
    elements = cursor.fetchall()

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=str(element[1]) if isinstance(element[1], str) else str(element[2]),
                    callback_data=f"select:{filter_type}:{element[0]}"
                )
            ]
            for element in elements
        ] + [
            [InlineKeyboardButton(text="🔍Назад", callback_data="ops_v_filters")]
        ]
    )

    await  callback.message.answer("Виберіть фільтри які вам цікаві:", reply_markup=keyboard)