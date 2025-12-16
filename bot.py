import json
import os
from aiogram import Bot, Dispatcher, executor, types

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

MAX_CODES = 100
PREFIX = "NEWYEAR"
DATA_FILE = "users.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)


@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    user_id = str(message.from_user.id)
    data = load_data()

    if user_id in data:
        await message.answer(f"🎁 Твой промокод: {data[user_id]}")
        return

    if len(data) >= MAX_CODES:
        await message.answer("😔 Все промокоды уже разобрали.")
        return

    promo = f"{PREFIX}{len(data) + 1}"
    data[user_id] = promo
    save_data(data)

    await message.answer(f"🎉 Твой промокод: {promo}")


if __name__ == "__main__":
    executor.start_polling(dp)
