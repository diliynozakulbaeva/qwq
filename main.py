import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# Bot tokeningizni shu yerga yozing
# To'g'ri ko'rinish:
TOKEN = "8592367390:AAHOHdQdOaLfhh08MlRlnwvniDOA58WNz0Y"# Bot va Dispatcher ob'ektlarini yaratamiz
bot = Bot(token=TOKEN)
dp = Dispatcher()

# /start buyrug'i uchun handler
@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer(f"Salom {message.from_user.full_name}! Botga xush kelibsiz.")

# Foydalanuvchi yozgan har qanday matnni qaytaruvchi handler
@dp.message()
async def echo_handler(message: types.Message):
    await message.reply(f"Siz yozdingiz: {message.text}")

# Botni ishga tushirish funksiyasi
async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi.")


print("hello world")