from aiogram import types,filters,Router
rt=Router()
@rt.message(filters.Command("photo"))
async def photo(msg:types.Message):
    await msg.answer_photo("https://uz.wikipedia.org/wiki/Maru_%28mushuk%29")