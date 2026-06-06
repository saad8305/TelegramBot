from telegram.ext import ContextTypes
from database.database import(
    get_users_count,create_ticket,close_ticket,get_open_tickets,
    add_message,get_last_messages,get_all_users,add_broadcast)
from config.settings import ADMIN_ID
from notifications import get_notifications,mark_as_read
from handlers.admin_dashboard import dashboard_menu
from keyboards.menu import main_menu
from telegram import InlineKeyboardButton,InlineKeyboardMarkup

async def menu_handler(update,context):
    text=update.message.text
    user_id=update.effective_user.id
    user=update.effective_user
    #broadcast send
    if context.user_data.get("broadcast_mode"):
        users=get_all_users()
        message=text
        add_broadcast(users,message,is_pinned=1)
        for u in users:
            try:
                await context.bot.send_message(
                    chat_id=u[0],
                    text=f"📢New notification :\n\n{message}"
                )
            except:
                continue
        context.user_data["broadcast_mode"]=False
        await update.message.reply_text("📢your message has sent to all users")
        return
    #admin reply
    if context.user_data.get("reply_message"):
        target_user_id=context.user_data["reply_message"]
        await context.bot.send_message(
            chat_id=target_user_id,
            text=f"📩Admin message :\n\n{text}"
        )
        context.user_data.pop("reply_message")
        await update.message.reply_text("✅Message has sent")
        return
    #admin ticket reply
    if context.user_data.get("reply_ticket"):
        data=context.user_data["reply_ticket"]
        target_user_id=data["user_id"]
        ticket_id=data["ticket_id"]
        await context.bot.send_message(
            chat_id=target_user_id,
            text=f"📩Support message :\n\n{text}"
        )
        close_ticket(ticket_id)
        context.user_data.pop("reply_ticket")
        await update.message.reply_text("✅Message has sent")
        return
    #support
    if context.user_data.get("support_mode"):
        ticket_id=create_ticket(user_id,text)
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"""
#New ticket📩{ticket_id}
👤{user.first_name}
🆔{user_id}
💬{text}
📌To answer :
/reply {ticket_id} message
"""
        )
        context.user_data["support_mode"]=False
        await update.message.reply_text(
            f"✅Your message has been sent\n\nID : {ticket_id})"
        )
        return
    #menu
    if text=="👤Profile":
        await update.message.reply_text(
            f"""
🆔{user.id}
👤{user.first_name}
📛@{user.username if user.username else "not exists"}
"""
        )
        return
    elif text=="ℹ️Help":
        await update.message.reply_text(
            """
📚Bot guide :
Start&Restart : /start
📞Support
👤Profile
🔔Notifications
"""
        )
        return
    elif text=="📞Support":
        context.user_data["support_mode"]=True
        await update.message.reply_text("✉️Write your message : ")
        return
    #admin
    elif text=="📊Dashboard":
        if user_id!=ADMIN_ID:
            await update.message.reply_text("⛔No permission")
            return
        await update.message.reply_text(
            "📊Management panel",
            reply_markup=dashboard_menu(user_id)
        )
        return

    elif text=="👥Users":
        if user_id!=ADMIN_ID:
            return

        count=get_users_count()
        await update.message.reply_text(
            f"👥Users number :\n\n{count}"
        )
        return

    elif text=="💬Messages":
        if user_id!=ADMIN_ID:
            return

        messages=get_last_messages()
        if not messages:
            await update.message.reply_text("📭No message found!")
            return
        msg="💬Last messages :\n\n"
        for m in messages:
            uid,message,time=m
            keyboard=InlineKeyboardMarkup([
                [
                    InlineKeyboardButton("✉️Reply",callback_data=f"reply_msg:{uid}")
                ]
            ])
            msg+=f"👤{uid}\n💬{message}\n⏰{time}\n\n"

        await update.message.reply_text(msg)
        return

    elif text=="🎫Tickets":
        if user_id!=ADMIN_ID:
            return
        tickets=get_open_tickets()
        if not tickets:
            await update.message.reply_text("📭No ticket found !")
            return

        msg="🎫Open tickets list :\n\n"
        for t in tickets:
            ticket_id,uid,message=t
            msg+=f"#{ticket_id}👤{uid}\n💬{message}\n\n"
        await update.message.reply_text(msg)
        return

    elif text=="📊Statistics":
        if user_id!=ADMIN_ID:
            return

        count=get_users_count()
        await update.message.reply_text(
            f"""
📊Bot statistics :

👥Users : {count}
"""
        )
        return

    elif text=="🔙Exit":
        if user_id!=ADMIN_ID:
            return
        await update.message.reply_text("✅Exit successfully",reply_markup=main_menu(user_id))
        return

    elif text=="🔔Notifications":
        notifs=get_notifications(user_id)
        if not notifs:
            await update.message.reply_text("No notification found !")
            return

        msg="🔔Your notifications :\n\n"
        for n in notifs:
            notif_id,message,pinned,is_read,created_at=n
            icon="📌" if pinned else "🔔"
            status="🔴" if is_read==0 else "⚪"
            msg+=f"{icon} {status}\n{message}\n\n"
            mark_as_read(notif_id)
        await update.message.reply_text(msg)
        return

    elif text=="📢Send broadcast notification":
        if user_id!=ADMIN_ID:
            return
        context.user_data["broadcast_mode"]=True
        await update.message.reply_text("✍️Type your message :")
        return

    if not(
        context.user_data.get("reply_ticket") or
        context.user_data.get("reply_message") or
        context.user_data.get("support_mode") or
        context.user_data.get("broadcast_mode")
    ):
        add_message(user_id,text)
    await update.message.reply_text("❓Command not found")