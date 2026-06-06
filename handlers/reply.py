from telegram.ext import ContextTypes
from database.database import close_ticket
import os
import sqlite3
from config.settings import ADMIN_ID

async def reply_ticket(update,context):
    if update.effective_user.id!=ADMIN_ID:
        return

    if len(context.args)<2:
        await update.message.reply_text(
            "Use :\n/reply ticket_id message"
        )
        return
    ticket_id=int(context.args[0])
    message=" ".join(context.args[1:])
    conn=sqlite3.connect("database/users.db")
    cur=conn.cursor()
    cur.execute(
        "SELECT user_id FROM tickets WHERE id=?",
        (ticket_id,)
    )
    result=cur.fetchone()
    conn.close()
    if not result:
        await update.message.reply_text("Ticket not found")
        return

    user_id=result[0]
    await context.bot.send_message(
        chat_id=user_id,
        text=f"📩Support message :\n\n{message}"
    )
    close_ticket(ticket_id)
    await update.message.reply_text("✅Message has sent")