ADMIN_ID = 123456789

@dp.message(Command("admin"))
async def admin(message: types.Message):

    if message.from_user.id != ADMIN_ID:
        return

    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="➕ Add Product", callback_data="add_product")],
            [InlineKeyboardButton(text="📦 Products", callback_data="products")],
            [InlineKeyboardButton(text="📊 Stats", callback_data="stats")]
        ]
    )

    await message.answer("⚙️ Admin Panel", reply_markup=kb)
