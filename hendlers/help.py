from aiogram import types,filters,Router
rt=Router()
@rt.message("help")
async def help(msg:types.Message):
    await msg.answer("sizga nima yordam kerak")
    await msg.answer_photo("https://www.vecteezy.com/photo/8008351-cypress-tree-thuja-thuya-tuya")
    await msg.forward(9163840664)


