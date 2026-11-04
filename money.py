import asyncio
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

# === Sozlamalar ===
BOT_TOKEN = os.getenv("BOT_TOKEN", "")  # Bot token (.env dan)
ADMIN_ID = int(os.getenv("ADMIN_ID", "6653845419"))  # Admin ID
PRIVATE_GROUP_LINK = "https://t.me/+ErysY1ZhrZU3MmNi"  # Yopiq guruh linki

if not BOT_TOKEN:
    raise SystemExit("BOT_TOKEN topilmadi: .env faylga bot tokenini yozing (.env.example'ga qarang)")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# === Tugmalar ===
asosiy_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💰 Tariflar"), KeyboardButton(text="📦 Mening obunam")]
    ],
    resize_keyboard=True
)

orqaga_menu = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="⬅️ Orqaga")]],
    resize_keyboard=True
)


# === /start komandasi ===
@dp.message(Command("start"))
async def start_xabar(message: types.Message):
    matn = (
        "🎓 <b>Assalomu alaykum!</b>\n\n"
        "Sizni <b>Digital Product va AI 1.0</b> kurs botida kutib olamiz.\n\n"
        "Bu bot orqali siz kurs tariflari bilan tanishib, to‘lovni amalga oshirishingiz mumkin."
    )
    await message.answer(matn, parse_mode="HTML", reply_markup=asosiy_menu)


# === Tariflar ===
@dp.message(F.text == "💰 Tariflar")
async def tariflar(message: types.Message):
    matn = (
        "📊 <b>Tarif haqida ma'lumot:</b>\n\n"
        "💎 <b>Standart</b> — 297,000 so‘m (umrbod kirish)\n\n"
        "To‘lov uchun «📦 Mening obunam» bo‘limiga o‘ting."
    )
    await message.answer(matn, parse_mode="HTML", reply_markup=orqaga_menu)


# === Obuna (to‘lov tafsilotlari) ===
@dp.message(F.text == "📦 Mening obunam")
async def obuna(message: types.Message):
    matn = (
        "<b>💳 To‘lov ma’lumotlari:</b>\n\n"
        "💰 <b>Summa:</b> 297,000 so‘m\n"
        f"🆔 <b>Foydalanuvchi ID:</b> <code>{message.from_user.id}</code>\n\n"
        "💳 <b>Karta raqami:</b> <code>4023060519776826</code>\n\n"
        "To‘lovni amalga oshirgach, <b>chekni rasm yoki PDF shaklida</b> yuboring.\n\n"
        "📞 <b>Admin:</b> @erkinjon_olimov"
    )

    await message.answer(matn, parse_mode="HTML", reply_markup=orqaga_menu)


# === Chek yuborilganda ===
@dp.message(F.photo | F.document)
async def chek_yuborildi(message: types.Message):
    user = message.from_user
    caption = (
        f"💸 <b>Yangi to‘lov cheki yuborildi!</b>\n\n"
        f"👤 <b>Ism:</b> {user.full_name}\n"
        f"🆔 <b>ID:</b> <code>{user.id}</code>\n"
        f"💬 <b>Username:</b> @{user.username if user.username else 'yo‘q'}"
    )

    # Admin uchun inline tugma (tasdiqlash)
    tasdiq_tugma = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Tasdiqlash", callback_data=f"tasdiq_{user.id}")]
        ]
    )

    # Admin uchun xabar
    if message.photo:
        photo_id = message.photo[-1].file_id
        await bot.send_photo(chat_id=ADMIN_ID, photo=photo_id, caption=caption, parse_mode="HTML", reply_markup=tasdiq_tugma)
    elif message.document:
        doc_id = message.document.file_id
        await bot.send_document(chat_id=ADMIN_ID, document=doc_id, caption=caption, parse_mode="HTML", reply_markup=tasdiq_tugma)

    # Foydalanuvchiga xabar
    await message.answer(
        "✅ <b>Chek yuborildi!</b>\nAdmin uni tekshiradi, tasdiqlangandan so‘ng sizga kursga kirish havolasi yuboriladi.",
        parse_mode="HTML",
        reply_markup=asosiy_menu
    )


# === ADMIN to‘lovni tasdiqlasa ===
@dp.callback_query(F.data.startswith("tasdiq_"))
async def tasdiq_qilingan(callback: CallbackQuery):
    # foydalanuvchi ID sini ajratamiz
    user_id = int(callback.data.split("_")[1])

    # Foydalanuvchiga xabar yuborish
    await bot.send_message(
        chat_id=user_id,
        text=(
            "✅ <b>To‘lovingiz tasdiqlandi!</b>\n\n"
            f"📚 Endi kursga qo‘shilishingiz mumkin:\n👉 {PRIVATE_GROUP_LINK}\n\n"
            "Eslatma: bu havolani boshqalar bilan ulashmang."
        ),
        parse_mode="HTML"
    )

    # Admin uchun javob
    await callback.answer("Foydalanuvchiga tasdiq xabari yuborildi ✅", show_alert=True)


# === Orqaga ===
@dp.message(F.text == "⬅️ Orqaga")
async def orqaga(message: types.Message):
    await message.answer("🔙 Asosiy menyuga qaytdingiz.", reply_markup=asosiy_menu)


# === Botni ishga tushirish ===
async def main():
    print("🤖 Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())