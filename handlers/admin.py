from telegram import Update
from telegram.ext import ContextTypes
from database.database import (get_users_count,get_all_users)
import os
from config.settings import ADMIN_ID

async def admin_panel(update:Update,context:ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id!=ADMIN_ID:
        await update.message.reply_text("You have not permission to admin panel !")
        return

    users_count=get_users_count()
    await update.message.reply_text(f"""📊Management panel
                                    👥Users count{users_count}""")

async def broadcast(update:Update,context:ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id!=ADMIN_ID:
        return
    if not context.args:
        await update.message.reply_text("Type your message :\n")
        return

    message=" ".join(context.args)
    users=get_all_users()
    success=0
    failed=0
    for user in users:
        try:
            await context.bot.send_message(chat_id=user[0],text=message)
            success+=1
        except Exception:
            failed+=1
    await update.message.reply_text(f"""✅Send successfully
                                    Successfull : {success}
                                    Failed : {failed}""")