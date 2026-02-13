from aiogram import types, Router, F
import psycopg2

from DB import get_connection

router = Router()

@router.callback_query(F.data.startswith("delete_saved_op:"))
async def delete_saved_op(callback: types.CallbackQuery):

    conn = get_connection()
    cursor = conn.cursor()

    op_type = callback.data.split(":")[1]
    op_id = callback.data.split(":")[2]
    user_tg_id = callback.from_user.id

    cursor.execute("SELECT id from saved_op WHERE tg_id=%s AND op_type=%s AND op_id=%s", (user_tg_id, op_type, op_id))
    id = cursor.fetchone()

    if id :
        try:
            cursor.execute("DELETE FROM saved_op WHERE id=%s", (id,))
            conn.commit()
        except (Exception, psycopg2.Error) as error:
            await callback.answer("⚠️Не вдалось видалити", show_alert=True)
        else:
            await callback.answer("🗑️Успішно видалено", show_alert=True)
        finally:
            cursor.close()
    else:
        await callback.answer("❗Вже видалено", show_alert=True)

