from aiogram import types, Router
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

router = Router()


@router.callback_query(lambda c: c.data == "more_info")
async def menu(callback_query: types.CallbackQuery):

    await callback_query.message.delete()

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌍Про AIESEC", callback_data="show_more_info_about:aiesec")],
        [InlineKeyboardButton(text="🌱Волонтерські стажування", callback_data="show_more_info_about:ogv")],
        [InlineKeyboardButton(text="💼Професійні стажування", callback_data="show_more_info_about:ogta")],
        [InlineKeyboardButton(text="👩‍🏫Викладацькі стажування", callback_data="show_more_info_about:ogte")],
        [InlineKeyboardButton(text="🏠Головне меню", callback_data="menu")],
    ])

    await  callback_query.message.answer("ℹ️Про що б хотіли дізнатись більше:", reply_markup=keyboard)