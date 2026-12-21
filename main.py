import asyncio,logging
from aiogram import  Bot,Dispatcher
from confing.settings import token
from hendlers.start import rt as start

dp=Dispatcher()

async def main():
    bot =Bot(token=token)

    dp.include_routers(
        start,
    )

    await  dp.start_polling(bot)

if __name__=="__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
















