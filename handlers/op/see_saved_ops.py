from aiogram import types, Router, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from DB import get_connection

router = Router()

@router.callback_query(F.data.startswith("see_saved_ops"))
async def see_saved_ops(callback: types.CallbackQuery):

    await callback.message.delete()

    conn = get_connection()
    cursor = conn.cursor()

    tg_id = callback.from_user.id

    cursor.execute("SELECT op_type, op_id FROM saved_op WHERE tg_id=%s", (tg_id,))
    row = cursor.fetchone()

    if row is None:
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [
                InlineKeyboardButton(text="🎯Назад", callback_data="op_menu"),
            ],
            ])

        await callback.message.answer("ℹ️Ви ще не зберегли жодної пропозиції", reply_markup=keyboard)

    else:
        cursor.execute("SELECT op_type, op_id FROM saved_op WHERE tg_id=%s", (tg_id,))
        saved_ops = cursor.fetchall()

        op_info = []

        for op_type, op_id in saved_ops:
            query = f"SELECT name, duration, start_date, end_date, sdg, benefits, role_description, link FROM {op_type} WHERE id = %s"
            cursor.execute(query, (op_id,))
            info = cursor.fetchone()
            if info:
                name, duration, start_date, end_date, sdg, benefits, role_description, link = info
                op_info.append(
                    {
                        "op_type": op_type,
                        "op_id": op_id,
                        "name": name,
                        "duration": duration,
                        "start_date": start_date,
                        "end_date": end_date,
                        "sdg": sdg,
                        "benefits": benefits,
                        "role_description": role_description,
                        "link": link,
                    }
                )

    cursor.close()

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=op["name"], callback_data=f"show_op:{op['op_type']}:{op['op_id']}")]
            for op in op_info
        ] + [
            [InlineKeyboardButton(text="🎯Назада", callback_data="op_menu")]
        ]
    )

    await callback.message.answer("💾Збережені:", reply_markup=keyboard)