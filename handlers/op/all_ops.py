from aiogram import types, Router
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

router = Router()

@router.callback_query(lambda c: c.data == "all_ops")
async def all_ops(callback_query: types.CallbackQuery):
    await callback_query.message.delete()

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌱Волонтерські стажування", callback_data="see_op:ogv")],
        [InlineKeyboardButton(text="💼Професійні стожування", callback_data="see_op:ogt")],
        [InlineKeyboardButton(text="👩‍🏫Викладацькі стажування", callback_data="see_op:ogta")],
        [InlineKeyboardButton(text="🎯Назад", callback_data="op_menu")]
    ])

    await  callback_query.message.answer("📄Який тип вас цікавить?:", reply_markup=keyboard)