import asyncio
import logging
import sys
from os import getenv
import time

from aiogram import Bot, Dispatcher, html, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove, FSInputFile, CallbackQuery
from aiogram.utils import keyboard

from MIddeware import CounterMiddleware
from filter import Filter_role
from leave_router import leave_router
from Databaze.engine import session_maker, create_db
from Databaze.queries import add_user, get_user, get_users, get_user_by_telegram_name, add_admin, update_user_role, \
    get_users_for_admin, user_role, get_admins
from buttons_text import Buttons
from handlers.media_handler import media_router
from keyboards import home, start, як_справи, message_kb, Yhaker29, Clicker, pets_h_or_e, pets_dog_or_cat, \
    pets_bool_or_goat, new_admin_list, delete_admin
from state import Menu
from config import settings

TOKEN = settings.TOKEN
dp = Dispatcher()
dp.include_router(media_router)
dp.include_router(leave_router)

dp.message.middleware(CounterMiddleware())

@dp.message(F.text=='Ні',Menu.mood)
@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(
        text=f"Привіт, {html.bold(message.from_user.full_name)}!", reply_markup=start()
    )

    async with session_maker() as session:
        user=await get_user(session,message.from_user.id)
        if not user:
            await add_user (session=session, telegram_id=message.from_user.id, telegram_name=message.from_user.full_name,user_name=message.from_user.username)

@dp.message(F.text==Buttons.all_rosilka,Filter_role("admin"))
async def all_rosilka_buttons(message: Message,state) -> None:
    await message.answer(text="Ведіть повідомлення яку хочите відіслати всім")
    await state.set_state(Menu.all_rosilka)

@dp.message(F.text==Buttons.message,Filter_role("admin"))
async def message_buttons(message: Message,state) -> None:
    async with session_maker() as session:
        users=await get_users(session)
    await message.answer(text="Натисніть на користувача якому ви хочете надіслати повідомлення",reply_markup=message_kb(users))
    await state.set_state(Menu.message)

@dp.message(Menu.message,Filter_role("admin"))
async def message_buttons(message: Message,state) -> None:
    user=message.text
    async with session_maker() as session:
        user1=await get_user_by_telegram_name(session,user)
        if user1:
            await message.answer(text=f"Ведіть повідомлення яке ви відправите {user}")
            await state.set_state(Menu.message_state)
            await state.update_data(user1=user1.telegram_id)
            await state.update_data(user1_name=user1.telegram_name)

        else:
            await message.answer(text=f"Вибери існуйочого користувача!!! геній")

@dp.message(Menu.message_state,Filter_role("admin"))
async def message_buttons(message: Message,state) -> None:
    async with session_maker() as sesion:
        user_role1 = await user_role(sesion, message.from_user.id)
    text=message.text
    data=await state.get_data()
    user=data.get("user1")
    user1_name= data.get("user1_name")
    await message.copy_to(chat_id=user)
    await state.set_state(None)
    await message.answer(text=f"Це повідомлення надіслано до {user1_name}",reply_markup=home(user_role1=="admin"))

@dp.message(Menu.all_rosilka,Filter_role("admin"))
async def  all_rosilka_buttons(message: Message,state) -> None:
    await state.set_state(None)
    async with session_maker() as session:
        userts= await get_users(session)
        for user in userts :
            try:
                await message.copy_to(user.telegram_id)
            except:
                print(user.telegram_name,"block your bot")


@dp.message(F.text == "/command1")
async def echo_handler(message: Message, state) -> None:
    async with session_maker() as sesion:
        user_role1 = await user_role(sesion, message.from_user.id)
    await message.answer(text="1", reply_markup=home(user_role1=="admin"))


@dp.message(F.photo)
async def photo_handler(message: Message) -> None:
    await message.answer(text=f"Що?")


@dp.message(F.text.lower().contains(Buttons.hello), F.from_user.id == settings.ADMIN_ID)
async def echo_handler(message: Message) -> None:
    await message.answer(text=f"Привіт господару")


@dp.message(F.text.lower() == Buttons.goodbye, F.from_user.id == settings.ADMIN_ID)
async def echo_handler(message: Message) -> None:
    await message.answer(text=f"пака господару")


@dp.message(F.voice)
async def photo_handler(message: Message) -> None:
    await message.answer(text=f"Що?")


@dp.message(F.text == "добрий день")
async def echo_handler(message: Message) -> None:
    await message.answer(text=f"допобачення")


@dp.message(F.text == "hello")
async def echo_handler(message: Message) -> None:
    await message.answer(text=f"Goodbye")


@dp.message(F.text == "goodbye")
async def echo_handler(message: Message) -> None:
    await message.answer(text=f"hello")


@dp.message(F.text == "як справи?")
async def echo_handler(message: Message, state) -> None:
    await message.answer(text=f"обери", reply_markup=як_справи())


@dp.message(F.text == "погано")
async def echo_handler(message: Message, state) -> None:
    async with session_maker() as sesion:
        user_role1 = await user_role(sesion, message.from_user.id)
    await message.answer(text=f"що сталося?", reply_markup=home(user_role=="admin"))


@dp.message(F.text == "середнье")
async def echo_handler(message: Message, state) -> None:
    async with session_maker() as sesion:
        user_role1 = await user_role(sesion, message.from_user.id)
    await message.answer(text=f"це добре!", reply_markup=home(user_role=="admin"))


@dp.message(F.text == Buttons.roblox)
async def echo_handler(message: Message) -> None:
    async with session_maker() as sesion:
        user_role1 = await user_role(sesion, message.from_user.id)
    await message.answer(
        text=f"РОООООООООООООООООООООООООООООООООООООООООООООООООООООООБЛОКС!!!!!!!",
        reply_markup=home(user_role1=="admin"))
    await message.answer_sticker(
        sticker=(
            "CAACAgIAAxkBAAIPHGqQPHqdpiJSXXliRrLJ7VoqawWZAALohwACozrASKe8I-gTzQHwPQQ"
        )
    )

@dp.message(F.text=='тварина')
async def echo_handler(message: Message, state) -> None:
    await message.answer(text="обери",reply_markup=pets_h_or_e())

@dp.callback_query(F.data=="home pet")
async def echo_handler(query: CallbackQuery) -> None:
    await query.message.edit_text(text="касний вибір! тепер обери це!",reply_markup=pets_dog_or_cat())

@dp.callback_query(F.data=="exotic pet")
async def echo_handler(query: CallbackQuery) -> None:
    await query.message.edit_text(text="дикий вибір! тепер обери це!", reply_markup=pets_bool_or_goat())

@dp.callback_query(F.data=="pets_bool")
async def echo_handler(query: CallbackQuery) -> None:
    await query.answer(text="Кабан як свиня ну таке саме")

@dp.callback_query(F.data=="pets_goat")
async def echo_handler(query: CallbackQuery) -> None:
    await query.answer(text="Козел ну як баран тільки завод молока")

@dp.callback_query(F.data=="pets_cat")
async def echo_handler(query: CallbackQuery) -> None:
    await query.answer(text="У мене є кіт! Ну точніше 2 коти...")

@dp.callback_query(F.data=="pets_dog")
async def echo_handler(query: CallbackQuery) -> None:
    await query.answer(text="У мого друга є вобака вже їй 20 років! Або більше... час летить..........")

@dp.callback_query(F.data.startswith("clicked"))
async def echo_handler(query: CallbackQuery,state):
    clicks=query.data.split("*")[1]
    await state.update_data(clicks=int(clicks)+1)
    await query.message.edit_text(f"рахунок {clicks}",reply_markup=Clicker(int(clicks)+1))

@dp.callback_query(F.data.startswith("finish_clicker"))
async def echo_handler(query: CallbackQuery,state):
    data=await state.get_data()
    await query.message.edit_text(text=f"ваш рахунок {data.get("clicks")} був завершений")

@dp.callback_query(F.data.startswith("PATRICK"))
async def echo_handler(query: CallbackQuery) -> None:
    await query.answer(text="розмова з ПАТРІКОМ")
    await query.message.edit_text("ти стаоауиютворпулш дуипіпорівррнетпідтомичм")
    time.sleep(5)
    await query.message.edit_text("ти зрозумів?")
    time.sleep(2)
    await query.message.edit_text("лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-ліг"
                                  "у-лігу-лігу-лігу-лігу"
                                  "-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лі"
                                  "гу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-л"
                                  "ігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-л"
                                  "ігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лі"
                                  "гу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-ліг"
                                  "у-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу"
                                  "-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-л"
                                  "ігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лі"
                                  "гу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-ліг"
                                  "у-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу"
                                  "-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-л"
                                  "ігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лі"
                                  "гу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-ліг"
                                  "у-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу"
                                  "-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-л"
                                  "ігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лі"
                                  "гу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-ліг"
                                  "у-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу"
                                  "-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-л"
                                  "ігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лі"
                                  "гу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-ліг"
                                  "у-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-л"
                                  "ігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лі"
                                  "гу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лі"
                                  "гу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу"
                                  "-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-л"
                                  "ігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-ліг"
                                  "у-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-"
                                  "лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу-лігу")
    await query.message.answer_sticker(
        sticker=(
                "CAACAgIAAxkBAAIHEGrk22ZbBX279IPuE5Frip_lg5JAAALeAAOWn4wOxNomL8VTYbQ9BA"))
    # info=query.data
    # list_info=info.split("*")
    # if list_info[1]=="100":
    #     print(100)
    # elif list_info[1]=="101":
    #     print(101)\

@dp.message(F.text=="клікер")
async def echo_handler(message: Message, state):
    msg=await message.answer(text="ЗАПУСК КЛІКЕРА")
    time.sleep(2)
    await msg.delete()
    data=await state.get_data()
    clicks=(data.get("clicks"))
    if not clicks:
        clicks=0
    await message.answer("Клікер ЗАПУЩЕНО!",reply_markup=Clicker(clicks))

@dp.message(F.text=="add admin",Filter_role("admin"))
async def echo_handler(message: Message, state):
    await state.set_state(None)
    async with session_maker() as sesion:
        users=await get_users_for_admin(sesion)
    await message.answer(text="виберіть користувача",reply_markup=new_admin_list(users))

@dp.callback_query(F.data.startswith("add_admin"),Filter_role("admin"))
async def add_admin (callback_query: CallbackQuery):
    async with session_maker() as sesion:
        await update_user_role(sesion,int(callback_query.data.split("add_admin")[1]),"admin")
        await callback_query.answer(text="admin added!")
        await callback_query.message.delete()
    pass

@dp.message(Menu.add_admin,Filter_role("admin"))
async def echo_handler(message: Message, state):
    await state.set_state(None)
    async with session_maker() as sesion:
        user=await add_admin (sesion,int(message.text))
        if user:
            await update_user_role(sesion,int(message.text),"admin")

@dp.callback_query(F.data.startswith("cancel_add_admin"),Filter_role("admin"))
async def cancel_add_admin (callback_query: CallbackQuery):
    await callback_query.message.delete()
    await callback_query.answer(text="canceled!")

@dp.message(F.text=="delete admin",Filter_role("admin"))
async def echo_handler(message: Message, state):
    await state.set_state(None)
    async with session_maker() as sesion:
        users=await get_admins(sesion)
    await message.answer(text="виберіть користувача", reply_markup=delete_admin(users))

@dp.callback_query(F.data.startswith("delete_admin"),Filter_role("admin"))
async def add_admin (callback_query: CallbackQuery):
    async with session_maker() as sesion:
        await update_user_role(sesion, int(callback_query.data.split("delete_admin")[1]), "host")
        await callback_query.answer(text="admin deleted!")
        await callback_query.message.delete()
    pass

@dp.message(F.text=="Yhaker29")
async def echo_handler(message: Message, state) -> None:
    await message.answer(text="kjhbrenkmldcnbjmd xdtnblvkmjcndshn jrenm jfeygdfvdfk ",reply_markup=Yhaker29())


@dp.message(F.text == "добре")
async def echo_handler(message: Message, state) -> None:
    async with session_maker() as sesion:
        user_role1 = await user_role(sesion, message.from_user.id)
    await message.answer(text=f"класно!", reply_markup=home(user_role1=="admin"))

@dp.message(F.text == "Дай фото")
async def echo_handler(message: Message) -> None:
    dx = await message.answer_photo(
        photo=FSInputFile(r"C:\Users\Yahakerr\Downloads\Ukraine.jpg")
    )
    print(dx.photo[-1].file_id)
    await message.answer_photo(
        photo="AgACAgIAAxkDAAIcaGqtZSnoF03mMvtrVgwHdS_G7o1sAAJwH2sbnPhxSZWdcdX7C2K7AQADAgADeAADPQQ"
    )
    # await message.answer_photo(photo
    #     ='https://static.ukrinform.com/photos/2022_12/thumb_files/630_360_1671628705-480.jpeg',
    #         caption='Слава Україні',show_caption_above_media=True)


# @dp.message()
# async def echo_handler(message: Message) -> None:
#         await message.send_copy(chat_id=message.chat.id)
async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await create_db()
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
