#модуль для очищення БД від опок які будуть через 7 днів, або <= сьогодні, працює асинхронно в фоні
import datetime
from DB import get_connection
import asyncio

today = datetime.date.today()
target_data = today + datetime.timedelta(days=7)

tables_names = (
    "ops_ogt",
    "ops_ogv",
    "ops_ogta"
)

def cleaner():
    conn = get_connection()
    cursor = conn.cursor()

    for table in tables_names:
        cursor.execute(f"DELETE FROM {table} WHERE start_date = %s OR start_date <= %s", (target_data, today, ))
        conn.commit()

    cursor.close()
    print("DB cleaned successfully")


async def run_cleaner(hours=22, minutes=0):
    while True:
        now = datetime.datetime.now()
        run_time = now.replace(hour=hours, minute=minutes, second=0, microsecond=0)

        if now > run_time:
            run_time += datetime.timedelta(days=1)

        sleep_seconds = (run_time - now).total_seconds()
        print(f"🕒 Next clean scheduled at {run_time}, sleeping for {sleep_seconds/3600:.2f} hours...")
        await asyncio.sleep(sleep_seconds)

        print("DB is cleaning...")
        await asyncio.to_thread(cleaner)