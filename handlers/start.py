from telegram import Update
from telegram.ext import ContextTypes
from keyboards.menu import main_menu
from notifications import save_notification
from config.settings import ADMIN_ID
from database.database import add_user

async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    user=update.effective_user
    user_id=user.id
    add_user(telegram_id=user.id,
        first_name=user.first_name,
        username=user.username)

    save_notification(
        user_id,
        "Welcome to Saad bot👋")
    await update.message.reply_text(
        f"Hi {user.first_name}👋\nWelcome to Saad Bot🚀",
        reply_markup=main_menu(user.id)
    )
    if user_id!=ADMIN_ID:
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"""
🔔New user has been starts the bot !!

👤{user.first_name}
🆔{user_id}
📛@{user.username if user.username else "None"}
"""
        )

        save_notification(
            ADMIN_ID,
            f"👤New user : {user.first_name} ({user_id})"
        )