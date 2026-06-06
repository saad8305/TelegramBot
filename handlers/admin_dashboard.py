from telegram import ReplyKeyboardMarkup
from config.settings import ADMIN_ID

def dashboard_menu(user_id):
    if user_id!=ADMIN_ID:
        return ReplyKeyboardMarkup([["⛔No permission!!"]],resize_keyboard=True)

    buttons=[
        ["👥Users","💬Messages"],
        ["🎫Tickets","🔔Norifications"],
        ["📊Statistics","🔙Exit"],
        ["📢Send broadcast notification"]
    ]
    return ReplyKeyboardMarkup(buttons,resize_keyboard=True)