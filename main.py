from aiogram import Bot, Dispatcher, executor, types

API_TOKEN = '<API_TOKEN>'
chatid = '<CHAT_ID_TELEGRAM>'

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    await message.reply("Hello!")


if __name__ == '__main__':
   executor.start_polling(dp)

