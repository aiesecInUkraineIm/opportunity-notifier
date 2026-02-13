from aiogram import types, Router, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from handlers.photo_convertor.convertor import convert


from DB import get_connection

router = Router()

@router.callback_query(F.data.startswith("show_more_info_about:"))
async def see_op(callback: types.CallbackQuery):

    await callback.message.delete()

    conn = get_connection()
    cursor = conn.cursor()

    info_type = callback.data.split(":")[1]

    cursor.execute("SELECT info_text, info_photo FROM products_info WHERE info_type=%s", (info_type,))
    raw = cursor.fetchall()
    cursor.close()

    if raw:
        product_text = raw[0][0]
        product_photo = raw[0][1]

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="ℹ️Назад", callback_data="more_info")],
    ])

    if product_photo is None:
        await callback.message.answer(f"Про програму: \n\n{product_text}", reply_markup=keyboard)
    else:
        await callback.message.answer_photo(
            photo=convert(product_photo),
            caption=f"ℹ️Про програму: \n\n{product_text}",
            reply_markup=keyboard,)
