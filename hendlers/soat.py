from aiogram import types,filters,Router
import datetime
rt=Router()
@rt.message(filters.Command("soat"))
async def soat(msg:types.Message):
    await msg.answer(str((msg.date + datetime.timedelta(hours=5)).hour))
