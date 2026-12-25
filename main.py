import asyncio,logging
from aiogram import  Bot,Dispatcher
from confing.settings import token
from hendlers.start import rt as start
from hendlers.help import rt as help
from hendlers.mashina import rt as mashina
from hendlers.photo import rt as photo
from hendlers.soat import rt as soat
from hendlers.tekshir import rt as tekshir
from hendlers.user import rt as user

dp=Dispatcher()

async def main():
    bot =Bot(token=token)

    dp.include_routers(
        start,
        help,
        mashina,
        photo,
        soat,
        tekshir,
        user,
    )

    await  dp.start_polling(bot)

if __name__=="__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
















