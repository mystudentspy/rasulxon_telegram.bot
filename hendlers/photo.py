from aiogram import types,filters,Router
rt=Router()
@rt.message(filters.Command("photo"))
async def photo(msg:types.Message):
    await msg.answer("sizga qanday rasm kerak")
    await msg.answer_photo()