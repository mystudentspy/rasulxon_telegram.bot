from aiogram import types,filters,Router
rt=Router()
@rt.message(filters.Command("tekshir"))
async def hhhhh(msg: types.Message):
    info = msg.chat
    if info.type == "private":
        n = "siz lichkadasiz\n"
        n += f"ism: {info.first_name}\n"
        n += f"id: {info.id}\n"
        n += f"username: @{info.username}\n"
        if info.last_name:
            n += f"familya: {info.last_name}\n"
        else:
            n += f"familya: mavjud emas\n"
        await msg.reply(n)
    else:
        n = "siz guruhdasiz\n"
        n += f"guruh: {info.title}\n"
        n += f"id: {info.id}\n"
        n += f"username: @{info.username}\n"
        await msg.answer(n)