from enum import StrEnum


class Style(StrEnum):
    success='success'
    primary='primary'
    danger='danger'

class Buttons(StrEnum):
    hello = "привіт"
    goodbye = "пока"
    roblox="Roblox🔲"
    all_rosilka="Масова росилка"
    message="Повідомлення"
    Clicker="клікер"
    add_admin="add admin"
    delite_admin="delete admin"
admin_buttons= {
    Buttons.hello.value: Style.success,
    Buttons.goodbye.value: Style.danger,
    Buttons.roblox: None,
    Buttons.all_rosilka: None,
    Buttons.message: None,
    Buttons.Clicker: None,
    Buttons.add_admin: None,
    Buttons.delite_admin: None,
}

