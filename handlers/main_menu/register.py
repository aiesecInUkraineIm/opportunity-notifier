from aiogram import types, Router
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

router = Router()


@router.callback_query(lambda c: c.data == "register")
async def register(callback_query: types.CallbackQuery):

    await callback_query.message.delete()

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌱Волонтерські стажування", url="https://aiesecinukraine.typeform.com/to/T8mymI?utm_source=Website&utm_medium=cpc&utm_campaign=oGV_MC_MC&utm_content=oGV_page_MC&utm_program=OGV.25.1&typeform-source=aiesec.ua#&cid=1410225021.1755606764")],
        [InlineKeyboardButton(text="💼Професійні стажування", url="https://aiesecinukraine.typeform.com/to/x3ElQE3g?utm_source=Website&utm_medium=cpc&utm_campaign=oGTa_MC_MC&utm_content=oGTa_page_MC&utm_program=OGTa.25.1&typeform-source=aiesec.ua#&cid=1410225021.1755606764")],
        [InlineKeyboardButton(text="👩‍🏫Викладацькі стажування", url="https://aiesecinukraine.typeform.com/to/IN7EuwqJ?utm_source=Website&utm_medium=cpc&utm_campaign=oGTe_MC_MC&utm_content=oGTe_page_MC&utm_program=OGTe.25.1&typeform-source=aiesec.ua#&cid=1410225021.1755606764")],
        [InlineKeyboardButton(text="🏠Головне Меню", callback_data="menu")],
    ])
    await callback_query.message.answer("📋Оберіть тип стажування:", reply_markup=keyboard)
