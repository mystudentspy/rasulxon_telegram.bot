from aiogram import types,filters,Router
rt=Router()
@rt.message(filters.Command("help"))
async def help(msg:types.Message):
    await msg.answer("sizga nima yordam kerak")
