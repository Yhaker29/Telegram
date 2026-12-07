from aiogram.types import WebAppInfo
from aiogram.utils.keyboard import ReplyKeyboardBuilder,InlineKeyboardBuilder
from sqlalchemy.testing.suite.test_reflection import users

from buttons_text import Buttons, admin_buttons
from config import settings


def home(isadmin=None):
    keyboard = ReplyKeyboardBuilder()
    for btn in admin_buttons:
        if isadmin:

                # keyboard.button(text=btn, style="danger")
            keyboard.button(text=btn,style=admin_buttons.get(btn))
    keyboard.button(text='як справи?', style='primary')
    keyboard.button(text='дай наліпку')
    keyboard.button(text='Дай фото')
    keyboard.button(text="тварина")
    keyboard.button(text="смішний факт")

    return keyboard.adjust(4).as_markup(resize_keyboard=True)

def message_kb(users):
    keyboard = ReplyKeyboardBuilder()
    for user in users:
        keyboard.button(text=user.telegram_name)
    return keyboard.adjust(3).as_markup(resize_keyboard=True)

def start():
    keyboard = ReplyKeyboardBuilder()
    keyboard.button(text='thhfg')
    keyboard.button(text='gfgfgfrfff')
    keyboard.button(text='/command1')
    return keyboard.adjust(4).as_markup(resize_keyboard=True)
def як_справи():
    keyboard = ReplyKeyboardBuilder()
    keyboard.button(text='добре',style='success')
    keyboard.button(text='середнье', style='primary')
    keyboard.button(text='погано',style='danger')
    return keyboard.adjust(4).as_markup(resize_keyboard=True)
def наліпка():
    keyboard = ReplyKeyboardBuilder()
    keyboard.button(text='Так',style='success')
    keyboard.button(text='Ні', style='danger')
    return keyboard.adjust(4).as_markup(resize_keyboard=True)

def наліпка_адмін():
    keyboard = ReplyKeyboardBuilder()
    keyboard.button(text='Так, додати наліпку',style='success')
    keyboard.button(text='Ні, скасувати ', style='danger')
    return keyboard.adjust(4).as_markup(resize_keyboard=True)

def Yhaker29():
    keyboard = InlineKeyboardBuilder()
    keyboard.button(text='helo I`m poo',url='https://github.com/Yhaker29')
    keyboard.button(text='helo I`m not poo',url='https://99oef.mssg.me/')
    keyboard.button(text="discord",web_app=WebAppInfo(url="https://discord.com/channels/@me"))
    keyboard.button(text="dfvesdgfdlmjvnmc",callback_data='menu*100')
    keyboard.button(text="dfvesdgfdlmjvnmc",callback_data='menu*101')
    return keyboard.adjust(4).as_markup(resize_keyboard=True)

def Clicker(clicks=0):
    keyboard = InlineKeyboardBuilder()
    keyboard.button(text="КЛІКНУТИ",style='success',callback_data=f'clicked*{clicks}')
    keyboard.button(text="завершити", style='danger',callback_data="finish_clicker")
    return keyboard.adjust(1).as_markup(resize_keyboard=True)

def pets_h_or_e():
    keyboard = InlineKeyboardBuilder()
    keyboard.button(text="Домашня тварина",style='success',callback_data="home pet")
    keyboard.button(text="Дика тварина",style='danger',callback_data="exotic pet")
    return keyboard.adjust(2).as_markup(resize_keyboard=True)

def pets_dog_or_cat():
    keyboard = InlineKeyboardBuilder()
    keyboard.button(text="кіт",callback_data="pets_cat")
    keyboard.button(text="собака", callback_data="pets_dog")
    return keyboard.adjust(2).as_markup(resize_keyboard=True)

def pets_bool_or_goat():
    keyboard = InlineKeyboardBuilder()
    keyboard.button(text="бик", callback_data="pets_bool")
    keyboard.button(text="козел", callback_data="pets_goat")
    keyboard.button(text="PATRICK", callback_data="PATRICK")
    return keyboard.adjust(2).as_markup(resize_keyboard=True)

def new_admin_list(users):
    keyboard = InlineKeyboardBuilder()
    for user in users:
        keyboard.button(text=user.telegram_name,callback_data=f"add_admin {user.telegram_id}")
    keyboard.button(text="скасувати",callback_data=f"cancel_add_admin", style='danger')
    return keyboard.adjust(2).as_markup(resize_keyboard=True)

def delete_admin(users):
    keyboard = InlineKeyboardBuilder()
    for user in users:
        keyboard.button(text=user.telegram_name, callback_data=f"delete_admin {user.telegram_id}")
        keyboard.button(text="скасувати", callback_data=f"cancel_add_admin", style='danger')
        return keyboard.adjust(2).as_markup(resize_keyboard=True)