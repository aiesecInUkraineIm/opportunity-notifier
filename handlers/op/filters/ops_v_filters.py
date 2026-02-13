from aiogram import types, Router
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

router = Router()

@router.callback_query(lambda c: c.data == "ops_v_filters")
async def ops_v_filters(callback_query: types.CallbackQuery):

    await callback_query.message.delete()

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Тип стажування", callback_data="filter_keyboard:ops_types")],
        [InlineKeyboardButton(text="Тривалість", callback_data="filter_keyboard:durations")],
        [InlineKeyboardButton(text="Сезон", callback_data="filter_keyboard:seasons")],
        [InlineKeyboardButton(text="Умови", callback_data="filter_keyboard:benefits")],
        [InlineKeyboardButton(text="Країна", callback_data="filter_keyboard:countries")],
        [InlineKeyboardButton(text="🔍Пошук", callback_data="search_v_filters")],
        [InlineKeyboardButton(text="🎯Назад", callback_data="op_menu")]
    ])


    await  callback_query.message.answer("🔍Налаштування фільтрів:", reply_markup=keyboard)