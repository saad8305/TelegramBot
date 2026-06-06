from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.database import(get_users_count,get_open_tickets,close_ticket)
import os
import sqlite3
from config.settings import ADMIN_ID

async def admin_buttons(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query=update.callback_query
    await query.answer()
    if update.effective_user.id!=ADMIN_ID:
        return

    data=query.data
    #users count
    if data=="users":
        count=get_users_count()
        await query.edit_message_text(f"👥Number of users : {count}")
    #tickets
    elif data=="tickets":
        tickets=get_open_tickets()
        if not tickets:
            await query.edit_message_text("There is no ticket yet!📭")
            return

        text="📩Open tickets :\n\n"
        keyboard=[]
        for t in tickets:
            ticket_id=t[0]
            user_id=t[1]
            message=t[2]
            text+=f"#{ticket_id}👤{user_id}\n💬{message}\n\n"
            keyboard.append([
                InlineKeyboardButton(
                    f"#Ticket👁{ticket_id}",
                    callback_data=f"ticket_{ticket_id}"
                )
            ])
        await query.edit_message_text(text,reply_markup=InlineKeyboardMarkup(keyboard))

    #open ticket
    elif data.startswith("ticket_"):
        ticket_id=int(data.split("_")[1])
        conn=sqlite3.connect("database/users.db")
        cur=conn.cursor()
        cur.execute(
            "SELECT user_id,message FROM tickets WHERE id=?",
            (ticket_id,))
        ticket=cur.fetchone()
        conn.close()
        if not ticket:
            await query.edit_message_text("Ticket not found!")
            return

        user_id,message=ticket
        keyboard=[
            [
                InlineKeyboardButton("Asnwer✍️",callback_data=f"reply_{ticket_id}_{user_id}")
            ],
            [
                InlineKeyboardButton("Close❌",callback_data=f"close_{ticket_id}")
            ]
        ]
        await query.edit_message_text(f"""#Ticket📩{ticket_id}👤{user_id}💬{message}""",
            reply_markup=InlineKeyboardMarkup(keyboard))
    #closing ticket
    elif data.startswith("close_"):
        ticket_id=int(data.split("_")[1])
        close_ticket(ticket_id)
        await query.edit_message_text("Ticket closed successfully✅")
    #reply to user
    elif data.startswith("reply_"):
        parts=data.split("_")
        ticket_id=parts[1]
        user_id=parts[2]
        context.user_data["reply_ticket"]={"ticket_id":ticket_id,"user_id":user_id}
        await query.message.reply_text("✍️Write your asnwer :")
    #broadcast
    elif data=="broadcast":
        await query.edit_message_text("📢Write your broadcast message :\n")
    #settings
    elif data=="settings":
        keyboard=[
            [InlineKeyboardButton("📢Broadcast",callback_data="set_broadcast")],
            [InlineKeyboardButton("🎫Tickets",callback_data="set_tickets")],
            [InlineKeyboardButton("🔙Back",callback_data="admin_back")],
        ]
        await query.edit_message_text("⚙️Bot settings : ",
                                      reply_markup=InlineKeyboardMarkup(keyboard))