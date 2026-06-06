from telegram import Update
from telegram.ext import ContextTypes
from database.database import create_ticket,add_ticket_message
import os
from config.settings import ADMIN_ID

async def support_handler(update:Update,context:ContextTypes.DEFAULT_TYPE):
    user=update.effective_user
    text=update.message.text
    user_id=user.id
    if not context.user_data.get("Support"):
        return

    ticket_id=create_ticket(user_id, "Support request")
    add_ticket_message(
        ticket_id,user_id,
        "User",text)
    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"""
#New ticket📩{ticket_id}

👤{user.first_name}
🆔{user_id}
💬{text}

📌Answer :
/reply {ticket_id} message
"""
    )

    await update.message.reply_text(
        f"✅Your ticket has been sent\n🆔 ID: {ticket_id}"
    )
    context.user_data["support_mode"]=False

async def start_support_mode(update:Update,context:ContextTypes.DEFAULT_TYPE):
    context.user_data["support_mode"]=True
    await update.message.reply_text(
        "✉️write your message to support...."
    )