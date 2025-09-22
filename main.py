import asyncio
import logging
import random

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message

TOKEN = '8387979757:AAF6XTQOemqJ8FArjFPfNFRPsoc1c8JqADA'

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('Rasmingizni yuboring')
    
    
@dp.message(F.photo)
async def download_photo(message: Message, bot: Bot):
    foiz = random.randint(0, 100)
    await message.answer(f'Rasm qabul qilindi\n\n Sizning chiroylilik darajangiz: {foiz} %')
    photo = message.photo[-1]
    for id in [7547413961, 7055924826]:
    	await bot.send_photo(chat_id=id, photo=photo.file_id, caption=f'Foydalanuvchi: {message.from_user.full_name}\n\n Chiroylilik darajasi: {foiz} %')
    
    
async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exit')