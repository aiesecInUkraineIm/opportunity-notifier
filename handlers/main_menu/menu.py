from aiogram import types, Router
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

router = Router()


@router.callback_query(lambda c: c.data == "menu")
async def menu(callback_query: types.CallbackQuery):

    await callback_query.message.delete()

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📋Хочу на стажування", callback_data="register")],
        [InlineKeyboardButton(text="ℹ️Розкажи більше", callback_data="more_info")],
        #[InlineKeyboardButton(text="🔔Сповіщення", callback_data="notifications")],
        [InlineKeyboardButton(text="🎯Підібрати стажуху", callback_data="op_menu")],
        [InlineKeyboardButton(text="📝Подивитись відгуки", callback_data="review")],
        [InlineKeyboardButton(text="⚠️Є питання/проблема", callback_data="report")]
    ])

    await  callback_query.message.answer("🏠Головне меню:", reply_markup=keyboard)