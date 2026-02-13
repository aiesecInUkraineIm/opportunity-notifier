import random, psycopg2
from aiogram import types, Router, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from handlers.photo_convertor.convertor import convert

from DB import get_connection

router = Router()

@router.callback_query(F.data.startswith("see_op:"))
async def see_op(callback: types.CallbackQuery):

    await callback.message.delete()

    conn = get_connection()
    cursor = conn.cursor()

    msg_info = {
        'name' : None,
        'duration' : None,
        'start_date' : None,
        'end_date' : None,
        'sdg' : None,
        'benefits' : None,
        'role' : None,
        'link' : None,
        'country' : None,
        'city' : None,
    }

    program_type = callback.data.split(":")[1]

    op_type = None

    user_id = callback.from_user.id

    if program_type == "ogv":
        op_type = "ops_ogv"
    elif program_type == "ogt":
        op_type = "ops_ogt"
    elif program_type == "ogta":
        op_type = "ops_ogta"

    cursor.execute(
        f"SELECT id FROM {op_type} WHERE id NOT IN (SELECT op_id FROM user_seen_ops WHERE tg_id=%s AND op_type=%s)",
        (user_id, op_type))
    all_ids = [row[0] for row in cursor.fetchall()]

    if not all_ids:
        cursor.execute("DELETE FROM user_seen_ops WHERE tg_id=%s AND op_type=%s", (user_id, op_type))
        conn.commit()

        cursor.execute(f"SELECT id FROM {op_type}")
        all_ids = [row[0] for row in cursor.fetchall()]

    if not all_ids:
        cursor.close()
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [
            InlineKeyboardButton(text="📄Назад", callback_data="all_ops")
            ]
        ])
        await callback.message.answer("⚠️Наразі немає доступних пропозицій", reply_markup=keyboard)
    else:
        id = random.choice(all_ids)

        cursor.execute(f"SELECT * FROM {op_type} WHERE id=%s", (id,))
        row = cursor.fetchone()

        cursor.execute(f"""SELECT b.benefit_text 
                           FROM ops_benefits ob 
                           JOIN benefits b ON ob.benefit_id = b.id
                           WHERE ob.op_id=%s AND ob.op_type=%s""", (id, op_type))
        row_benefits = cursor.fetchall()

        benefits_text = ", ".join([r[0] for r in row_benefits])

        cursor.execute(f"""SELECT d.duration_text
                           FROM ops_durations od
                           JOIN durations d ON od.duration_id = d.id
                           WHERE od.op_id=%s AND od.op_type=%s""", (id, op_type))
        duration = cursor.fetchone()

        cursor.execute(f"""SELECT c.country_name
                           FROM ops_countries oc
                           JOIN countries c ON oc.country_id = c.id
                           WHERE oc.op_id=%s AND oc.op_type=%s""", (id, op_type))
        country = cursor.fetchone()

        if row:
            msg_info['name'] = row[1]
            msg_info['duration'] = duration[0]
            msg_info['start_date'] = row[3]
            msg_info['end_date'] = row[4]
            msg_info['sdg'] = row[5]
            msg_info['benefits'] = benefits_text
            msg_info['role'] = row[7]
            msg_info['link'] = row[8]
            msg_info['country'] = country[0]
            msg_info['city'] = row[10]

        cursor.execute(f"SELECT sdg_photo FROM sdgs_num_photo WHERE sdg_code=%s",(msg_info['sdg'],))
        photo = cursor.fetchone()[0]

        cursor.execute("INSERT INTO user_seen_ops (tg_id, op_type, op_id) VALUES (%s, %s, %s)",
                       (callback.from_user.id, op_type, id))
        conn.commit()

        cursor.close()

        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [
                InlineKeyboardButton(text="📄Назад", callback_data="all_ops"),
                InlineKeyboardButton(text="💾", callback_data=f"save_op:{op_type}:{id}"),
                InlineKeyboardButton(text="➡️", callback_data=f"see_op:{program_type}"),
            ],
            ])

        await callback.message.answer_photo(
            photo=convert(photo),
            caption=f"📌Назва: {msg_info['name']}, {msg_info['duration']}\n"
                    f"\n🌍Буде в: {msg_info['city']} {msg_info['country']}\n"
                    f"\n📅Дати: {msg_info['start_date']} - {msg_info['end_date']}\n"
                    + (f"\n🌱Ціль сталого розвитку: {msg_info['sdg']} \n" if int(msg_info['sdg']) <= 17 else "")
                    + f"\n🏠Умови: {msg_info['benefits']}\n"
                    f"\n👤Роль стажера: {msg_info['role']}\n"
                    f"\n🔗Посилання: {msg_info['link']}",
            reply_markup=keyboard
        )