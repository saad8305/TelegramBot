from telegram.ext import ContextTypes
import sqlite3
from config.settings import ADMIN_ID
from database.database import add_ticket_message

async def admin_reply_handler(update,context):
    if update.effective_user.id!=ADMIN_ID:
        return

    if "reply_ticket" not in context.user_data:
        return

    data=context.user_data["reply_ticket"]
    user_id=data["user_id"]
    ticket_id=data["ticket_id"]
    message=update.message.text
    add_ticket_message(ticket_id,ADMIN_ID,"admin",message)
    await context.bot.send_message(
        chat_id=user_id,
        text=f"📩Support message :\n\n{message}"
    )
    conn=sqlite3.connect("database/users.db")
    cur=conn.cursor()
    cur.execute("""
        UPDATE tickets
        SET status='closed'
        WHERE id=?
    """,(ticket_id,))
    conn.commit()
    conn.close()
    context.user_data.pop("reply_ticket")
    await update.message.reply_text("Answer sended successfully✅")