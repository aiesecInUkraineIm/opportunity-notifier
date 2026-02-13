from aiogram import Router, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from handlers.photo_convertor.convertor import convert
import random

from DB import get_connection

router = Router()

last_id = {}

@router.callback_query(lambda c: c.data == "review")
async def review(callback_query: types.CallbackQuery):
    await callback_query.message.delete()
    user_id = callback_query.from_user.id
    # спливаюче повідомленя що вже час на стужуху
    if random.randint(1, 5) == 1:   # 20% шанс
        promo_keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [
                InlineKeyboardButton(text="✨ Гадаю так!", callback_data="register"),
                InlineKeyboardButton(text="Ще поки ні", callback_data="review")
            ]
        ])

        await callback_query.message.answer(
            "🤔 Можливо і тобі вже пора на стажування?",
            reply_markup=promo_keyboard
        )
        return

    conn = get_connection()
    cursor = conn.cursor()

    msg_info = {'name' : None,
                'country' : None,
                'season' : None,
                'photo' : None,
                'text' : None,}

    cursor.execute(
        "SELECT id FROM reviews WHERE id NOT IN "
        "(SELECT review_id FROM user_seen_reviews WHERE tg_id=%s)",
        (user_id,)
    )
    all_ids = [row[0] for row in cursor.fetchall()]

    if not all_ids:
        cursor.execute("DELETE FROM user_seen_reviews WHERE tg_id=%s", (user_id,))
        conn.commit()

        cursor.execute("SELECT id FROM reviews")
        all_ids = [row[0] for row in cursor.fetchall()]

    if not all_ids:
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🏠Головне меню", callback_data="menu")]
        ])
        await callback_query.message.answer("⚠️Наразі немає доступних пропозицій", reply_markup=keyboard)
        cursor.close()
        return  # вихід з функції

    new_id = random.choice(all_ids)

    if user_id in last_id and len(all_ids) > 1:
        while new_id == last_id[user_id]:
            new_id = random.choice(all_ids)

    last_id[user_id] = new_id

    cursor.execute(
        "SELECT 1 FROM user_seen_reviews WHERE tg_id=%s AND review_id=%s",
        (user_id, new_id)
    )
    row = cursor.fetchone()

    if row is None:
        cursor.execute(
            "INSERT INTO user_seen_reviews (tg_id, review_id) VALUES (%s, %s)",
            (user_id, new_id)
        )
        conn.commit()

    cursor.execute("SELECT * FROM reviews WHERE id = %s", (new_id,))
    row = cursor.fetchone()

    if row:
        msg_info['name'] = row[1]
        msg_info['country'] = row[2]
        msg_info['season'] = row[3]
        msg_info['photo'] = row[4]
        msg_info['text'] = row[5]

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🏠Головне меню", callback_data="menu"),
            InlineKeyboardButton(text="➡️", callback_data="review")
        ],
        ])

    photo_file = convert(msg_info['photo'])

    await callback_query.message.answer_photo(
        photo=photo_file,
        caption=f"📣Відгук від: {msg_info['name']}\n"
                f"\n🌍Була в: {msg_info['country']} ({msg_info['season']})\n"
                f"\n📝Відгук:\n{msg_info['text']}",
        reply_markup=keyboard
    )
