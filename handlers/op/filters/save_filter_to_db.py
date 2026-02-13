from aiogram import types, Router, F

from DB import get_connection

router = Router()

@router.callback_query(F.data.startswith("select:"))
async def filter(callback: types.CallbackQuery):

    conn = get_connection()
    cursor = conn.cursor()

    user_id = callback.message.from_user.id
    filter_type = callback.data.split(":")[1]
    filter_id = int(callback.data.split(":")[2])

    table = f"user_selected_{filter_type}"

    cursor.execute(f"SELECT 1 FROM {table} WHERE user_id = %s AND filter_id = %s", (user_id, filter_id,))
    exist = cursor.fetchone()

    if exist:
        cursor.execute(f"DELETE FROM {table} WHERE user_id = %s AND filter_id = %s", (user_id, filter_id,))
        conn.commit()
        await callback.answer("Видалено з збережених ❌", show_alert=True)
    else:
        cursor.execute(f"INSERT INTO {table} (user_id, filter_id) VALUES (%s, %s)", (user_id, filter_id,))
        conn.commit()
        await callback.answer("Збережено успішно ✅", show_alert=True)

    cursor.close()

