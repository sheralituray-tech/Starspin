import random
import aiosqlite
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command
import asyncio

TOKEN = "TOKENINGIZNI_BUYERGA_QOYING"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Menu
menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎰 Spin")],
        [KeyboardButton(text="💰 Balance"), KeyboardButton(text="🎁 Daily")],
        [KeyboardButton(text="👥 Referal"), KeyboardButton(text="🛒 Shop")]
    ],
    resize_keyboard=True
)

# Database yaratish
async def db_start():
    async with aiosqlite.connect("starpin.db") as db:
        await db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            coins INTEGER DEFAULT 1000
        )
        """)
        await db.commit()

# User qo'shish
async def add_user(user_id):
    async with aiosqlite.connect("starpin.db") as db:
        user = await db.execute_fetchone(
            "SELECT * FROM users WHERE user_id = ?",
            (user_id,)
        )

        if not user:
            await db.execute(
                "INSERT INTO users (user_id, coins) VALUES (?, ?)",
                (user_id, 1000)
            )
            await db.commit()

# Balance olish
async def get_balance(user_id):
    async with aiosqlite.connect("starpin.db") as db:
        user = await db.execute_fetchone(
            "SELECT coins FROM users WHERE user_id = ?",
            (user_id,)
        )
        return user[0]

# Coin qo'shish
async def add_coins(user_id, amount):
    async with aiosqlite.connect("starpin.db") as db:
        await db.execute(
            "UPDATE users SET coins = coins + ? WHERE user_id = ?",
            (amount, user_id)
        )
        await db.commit()

# Start
@dp.message(Command("start"))
async def start(message: types.Message):
    await add_user(message.from_user.id)

    text = f"🚀 Welcome to StarPin BOT!\n\n💰 Sizga 1000 coin berildi!"

    await message.answer(text, reply_markup=menu)

# Balance
@dp.message(lambda msg: msg.text == "💰 Balance")
async def balance(message: types.Message):
    coins = await get_balance(message.from_user.id)

    stars = coins // 500

    await message.answer(
        f"💰 Coins: {coins}\n⭐ Stars: {stars}"
    )

# Daily bonus
@dp.message(lambda msg: msg.text == "🎁 Daily")
async def daily(message: types.Message):
    reward = random.randint(100, 500)

    await add_coins(message.from_user.id, reward)

    await message.answer(
        f"🎁 Daily reward: +{reward} coin"
    )

# Spin
@dp.message(lambda msg: msg.text == "🎰 Spin")
async def spin(message: types.Message):
    user_id = message.from_user.id
    coins = await get_balance(user_id)

    if coins < 100:
        await message.answer("❌ Spin uchun 100 coin kerak")
        return

    await add_coins(user_id, -100)

    rewards = [0, 50, 100, 200, 500, 1000]
    reward = random.choice(rewards)

    await add_coins(user_id, reward)

    await message.answer(
        f"🎰 Baraban aylantirildi!\n\n🎁 Yutuq: {reward} coin"
    )

# Referal
@dp.message(lambda msg: msg.text == "👥 Referal")
async def referal(message: types.Message):
    bot_info = await bot.get_me()

    link = f"https://t.me/{bot_info.username}?start={message.from_user.id}"

    await message.answer(
        f"👥 Referal linkingiz:\n{link}"
    )

# Shop
@dp.message(lambda msg: msg.text == "🛒 Shop")
async def shop(message: types.Message):
    await message.answer(
        "🛒 SHOP\n\n⭐ 1 Star = 500 Coins"
    )from aiogram.filters import Command
from aiogram import types
import aiosqlite
)

# Botni ishga tushirish
async def main():
    await db_start()
    await dp.start_polling(bot)

asyncio.run(main())
