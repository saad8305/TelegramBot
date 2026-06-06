import matplotlib.pyplot as plt
import io
import sqlite3

def build_chart_image():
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
    rows=rows[::-1]
    if not rows:
        return None

    days=[r[0] for r in rows]
    values=[r[1] for r in rows]
    plt.figure()
    plt.plot(days,values,marker="o")
    plt.title("Activity Last 7 Days")
    plt.xlabel("Day")
    plt.ylabel("Messages")
    plt.xticks(rotation=45)
    plt.tight_layout()
    buffer=io.BytesIO()
    plt.savefig(buffer,format="png")
    buffer.seek(0)
    plt.close()
    return buffer