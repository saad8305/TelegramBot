import sqlite3
from telegram import Update
from telegram.ext import ContextTypes
from chart import build_chart_image
from config.settings import ADMIN_ID

def get_daily_stats():
    conn=sqlite3.connect("database/users.db")
    cur=conn.cursor()
    cur.execute("""
        SELECT substr(timestamp,1,10) as day,COUNT(*)
        FROM stats
        GROUP BY day
        ORDER BY day DESC
        LIMIT 7
    """)
    rows=cur.fetchall()
    conn.close()
    return rows[::-1]
#main dashboard
async def dashboard_buttons(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query=update.callback_query
    await query.answer()
    if update.effective_user.id!=ADMIN_ID:
        return
    data=query.data
    conn=sqlite3.connect("database/users.db")
    cur=conn.cursor()
    #users
    if data=="dash_users":
        cur.execute("SELECT COUNT(DISTINCT telegram_id) FROM users")
        users=cur.fetchone()[0]
        await query.edit_message_text(f"👥Users : {users}")
    #messages
    elif data=="dash_messages":
        cur.execute("SELECT COUNT(*) FROM messages")
        total=cur.fetchone()[0]
        cur.execute("""
            SELECT user_id,message,created_at
            FROM messages
            ORDER BY id DESC
            LIMIT 10
        """)
        last=cur.fetchall()

        msg=f"💬All messages : {total}\n\n🟢Last messages :\n\n"
        for uid,message,time in last:
            msg+=f"👤{uid}\n💬{message}\n⏰{time}\n\n"
        await query.edit_message_text(msg)
    #tickets
    elif data=="dash_tickets":
        cur.execute("SELECT id,user_id,message FROM tickets WHERE status='open'")
        tickets=cur.fetchall()
        if not tickets:
            await query.edit_message_text("📭no ticket found")
        else:
            msg="🎫Open tickets :\n\n"
            for tid,uid,message in tickets:
                msg+=f"#{tid}👤{uid}\n💬{message}\n\n"
            await query.edit_message_text(msg)
    #chart
    elif data=="dash_chart":
        image=build_chart_image()
        if image is None:
            await query.edit_message_text("no data found📊")
            conn.close()
            return
        await query.message.reply_photo(photo=image,caption="📊Last 7 days activity")
    conn.close()
    return

async def admin_message_buttons(update,context):
    query=update.callback_query
    await query.answer()
    data=query.data
    if data.startswith("reply_msg:"):
        user_id=int(data.split(":")[1])
        context.user_data["reply_message"]=user_id
        await query.message.reply_text("✍️Send your message to user")