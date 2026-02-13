from aiogram import types, Router, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from DB import get_connection


router = Router()


@router.callback_query(F.data == "search_v_filters")
async def search_v_filters(callback: types.CallbackQuery):
    await callback.message.delete()

    conn = get_connection()
    cursor = conn.cursor()
    user_id = callback.message.from_user.id

    filters = {
        "ops_types": [],
        "seasons": [],
        "durations": [],
        "countries": [],
        "benefits": []
    }

    # 1️⃣ Отримуємо вибрані фільтри користувача
    for filter_name in filters.keys():
        table = f"user_selected_{filter_name}"
        cursor.execute(f"SELECT filter_id FROM {table} WHERE user_id = %s", (user_id,))
        filters[filter_name] = [r[0] for r in cursor.fetchall()]

    results = []

    # 2️⃣ Якщо користувач не вибрав типи — беремо всі
    if not filters["ops_types"]:
        cursor.execute("SELECT id, table_name FROM ops_types")
        filters["ops_types"] = [r[0] for r in cursor.fetchall()]

    # 3️⃣ Перебираємо всі типи (gv, gt, ge...)
    for ops_type_id in filters["ops_types"]:
        cursor.execute("SELECT table_name FROM ops_types WHERE id = %s", (ops_type_id,))
        table_name = cursor.fetchone()[0]

        query = f"SELECT DISTINCT {table_name}.id, {table_name}.name, {table_name}.role_description, {table_name}.start_date, {table_name}.end_date, {table_name}.sdg, {table_name}.link, {table_name}.city FROM {table_name}"
        conditions = []

        # Фільтри
        if filters["countries"]:
            query += f" JOIN ops_countries oc ON {table_name}.id = oc.op_id AND oc.op_type = '{table_name}'"
            conditions.append(f"oc.country_id IN ({','.join(map(str, filters['countries']))})")

        if filters["durations"]:
            query += f" JOIN ops_durations od ON {table_name}.id = od.op_id AND od.op_type = '{table_name}'"
            conditions.append(f"od.duration_id IN ({','.join(map(str, filters['durations']))})")

        if filters["benefits"]:
            query += f" JOIN ops_benefits ob ON {table_name}.id = ob.op_id AND ob.op_type = '{table_name}'"
            conditions.append(f"ob.benefit_id IN ({','.join(map(str, filters['benefits']))})")

        # Сезони (якщо є)
        if filters["seasons"]:
            query += f" JOIN user_selected_seasons uss ON 1=1"  # приклад, бо у тебе немає явної таблиці для ops_seasons
            # умови для сезону можна додати тут

        if conditions:
            query += " WHERE " + " AND ".join(conditions)

        cursor.execute(query)
        rows = cursor.fetchall()  # тут fetchall() один раз
        for row in rows:
            results.append((row[0], row[1], table_name))  # id, name, table_name

    # 4️⃣ Виводимо результати
    if not results:
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[[InlineKeyboardButton(text="⬅️ Назад", callback_data="ops_v_filters")]]
        )
        await callback.message.answer("⚠️ За вибраними фільтрами нічого не знайдено.", reply_markup=keyboard)
        return

    for id_, name, table in results:
        print(table, id_)

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=name, callback_data=f"show_filtered_op:{table}:{id_}")]
            for id_, name, table in results
      ]  + [[InlineKeyboardButton(text="⬅️ Назад", callback_data="ops_v_filters")]]
    )

    await callback.message.answer("🔍 Результати пошуку:", reply_markup=keyboard)
