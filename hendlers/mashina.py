from aiogram import types,filters,Router
rt=Router()
@rt.message(filters.Command("mashina"))
async def mashina(msg:types.Message):
    await msg.answer("sizga qanday mashina kerar")