from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import ContextTypes
import os
from config.settings import ADMIN_ID
from database.database import get_users_count

async def admin_panel(update:Update,context:ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id!=ADMIN_ID:
        await update.message.reply_text("⛔No permission!!")
        return

    keyboard=[
        [InlineKeyboardButton("👥Users",callback_data="users")],
        [InlineKeyboardButton("📩Tickets", callback_data="tickets")],
        [InlineKeyboardButton("📢Broadcast send",callback_data="broadcast")],
        [InlineKeyboardButton("⚙️Settings",callback_data="settings")]
    ]
    reply_markup=InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "📊Management panel",
        reply_markup=reply_markup)