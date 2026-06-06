from telegram.ext import (Application,CallbackQueryHandler,CommandHandler,MessageHandler,filters)
import asyncio
from handlers.start import start
from handlers.help import help_command
from handlers.menu import menu_handler
from handlers.support import support_handler
from handlers.reply import reply_ticket
from handlers.admin_panel import admin_panel
from handlers.admin_buttons import admin_buttons
from handlers.admin_reply import admin_reply_handler
from handlers.admin_dashboard import dashboard_menu
from handlers.admin_dashboard_buttons import dashboard_buttons,admin_message_buttons
from database.database import (
    create_table,create_tickets_table,create_memory_table,create_profile_table,
    create_notifications_table,create_messages_table,create_ticket_messages_table
)
from config.settings import BOT_TOKEN
create_table()
create_tickets_table()
create_memory_table()
create_profile_table()
create_notifications_table()
create_messages_table()
create_ticket_messages_table()

app=Application.builder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start",start))
app.add_handler(CommandHandler("help",help_command))
app.add_handler(CommandHandler("admin",admin_panel))
app.add_handler(CommandHandler("dashboard",lambda u,c:u.message.reply_text(
    "📊Dashboard",
    reply_markup=dashboard_menu(u.effective_user.id)
)))
app.add_handler(CommandHandler("reply",reply_ticket))
app.add_handler(CommandHandler("broadcast",admin_panel))
app.add_handler(CallbackQueryHandler(dashboard_buttons,pattern="^dash_"))
app.add_handler(CallbackQueryHandler(admin_buttons,pattern="^admin_"))
app.add_handler(CallbackQueryHandler(admin_message_buttons,pattern="^reply_msg:"))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,menu_handler))

loop=asyncio.new_event_loop()
asyncio.set_event_loop(loop)
print("Bot Started...")
app.run_polling()