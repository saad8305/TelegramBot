from telegram import ReplyKeyboardMarkup
import os
from config.settings import ADMIN_ID

def main_menu(user_id:int):
    buttons=[
        ["👤Profile","ℹ️Help"],
        ["📞Support","🔔Notifications"]
    ]
    if user_id==ADMIN_ID:
        buttons.append(["📊Dashboard"])
    return ReplyKeyboardMarkup(buttons,resize_keyboard=True)