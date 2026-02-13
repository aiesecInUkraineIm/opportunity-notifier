import psycopg2
from aiogram import types, Router, F

from DB import get_connection

router = Router()

@router.callback_query(F.data.startswith("save_op:"))
async def save_op(callback: types.CallbackQuery):
    conn = get_connection()
    cursor = conn.cursor()

    tg_id = callback.from_user.id

    op_info = callback.data.split(":")

    op_type = str(op_info[1])
    op_id = int(op_info[2])

    cursor.execute("SELECT COUNT(*) FROM saved_op WHERE tg_id = %s", (tg_id,))
    count = cursor.fetchone()[0]

    if count < 5:
        cursor.execute("SELECT 1 FROM saved_op WHERE tg_id=%s AND op_type=%s AND op_id = %s ", (tg_id, op_type, op_id,))
        if cursor.fetchone() is None:
            try:
                cursor.execute("INSERT INTO saved_op (tg_id, op_type, op_id) VALUES (%s, %s, %s)",(tg_id, op_type, op_id,))
                conn.commit()
            except (Exception, psycopg2.Error) as error:
                await callback.answer("⚠️Не вдалось зберегти", show_alert=True)
                print(error)
            else:
                await callback.answer("💾Успішно збережено", show_alert=True)
            finally:
                cursor.close()

        else:
            await callback.answer("❗Вже збережено", show_alert=True)
    else:
        await callback.answer("❗Вже збережено максимальну кількість (5)", show_alert=True)