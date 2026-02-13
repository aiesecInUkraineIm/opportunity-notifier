from aiogram import types, Router
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

router = Router()

@router.callback_query(lambda c: c.data == "op_menu")
async def op_menu(callback_query: types.CallbackQuery):

    await callback_query.message.delete()

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📄Переглянути всі пропозиції", callback_data="all_ops")],
        [InlineKeyboardButton(text="🔍Переглянути пропозиції з фільтрами", callback_data="ops_v_filters")],
        [InlineKeyboardButton(text="💾Збережені", callback_data="see_saved_ops")],
        [InlineKeyboardButton(text="🏠Головне меню", callback_data="menu")]
    ])

    await  callback_query.message.answer("🎯Обери, що цікаво ✨:", reply_markup=keyboard)