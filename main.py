from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import wikipedia
import asyncio

# Bot tokeningizni shu yerga yozing
TOKEN = "8466497451:AAESi6OdfnARmvvsCELM97LfEWrkSp_qdxo"

wikipedia.set_lang("uz")

# Bot va dispatcher
bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Salom! Men sizga xohlagan mavzuingizda ma'lumot topib beraman.")

# Matn yuborilganda Wikipedia qidiruvi
@dp.message()
async def sendData(message: types.Message):
    try:
        respond = wikipedia.summary(message.text)
        await message.answer(respond)
    except:
        await message.answer("Bu mavzuga oid maqola topilmadi.")

async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
