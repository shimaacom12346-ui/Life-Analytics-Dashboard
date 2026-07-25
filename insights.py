import sqlite3


DB_NAME = "life.db"



def get_insights():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()


    cursor.execute("""
    SELECT SUM(hours)
    FROM activities
    """)

    total = cursor.fetchone()[0]


    if total is None:
        conn.close()
        return "📅 لا توجد بيانات للتحليل"



    cursor.execute("""
    SELECT category, SUM(hours)
    FROM activities
    GROUP BY category
    ORDER BY SUM(hours) DESC
    LIMIT 1
    """)

    top_category = cursor.fetchone()



    cursor.execute("""
    SELECT activity, SUM(hours)
    FROM activities
    GROUP BY activity
    ORDER BY SUM(hours) DESC
    LIMIT 1
    """)

    top_activity = cursor.fetchone()



    cursor.execute("""
    SELECT AVG(rating)
    FROM activities
    WHERE rating IS NOT NULL
    """)

    avg_rating = cursor.fetchone()[0]



    # أفضل يوم
    cursor.execute("""
    SELECT date, AVG(rating)
    FROM activities
    WHERE rating IS NOT NULL
    GROUP BY date
    ORDER BY AVG(rating) DESC
    LIMIT 1
    """)

    best_day = cursor.fetchone()



    # أسوأ يوم
    cursor.execute("""
    SELECT date, AVG(rating)
    FROM activities
    WHERE rating IS NOT NULL
    GROUP BY date
    ORDER BY AVG(rating) ASC
    LIMIT 1
    """)

    worst_day = cursor.fetchone()



    conn.close()



    msg = "🧠 تحليل حياتك\n\n"

    msg += f"⏱ إجمالي الساعات: {total} ساعة\n\n"



    if top_category:
        msg += (
            f"🔥 أكثر مجال:\n"
            f"{top_category[0]} "
            f"({top_category[1]} ساعة)\n\n"
        )


    if top_activity:
        msg += (
            f"⭐ أكثر نشاط:\n"
            f"{top_activity[0]} "
            f"({top_activity[1]} ساعة)\n\n"
        )



    if avg_rating:
        msg += (
            f"⭐ متوسط تقييم أيامك:\n"
            f"{round(avg_rating,2)} / 5\n\n"
        )



    if best_day:
        msg += (
            f"🏆 أفضل يوم:\n"
            f"{best_day[0]} "
            f"({round(best_day[1],1)} ⭐)\n\n"
        )


    if worst_day:
        msg += (
            f"⚠️ أسوأ يوم:\n"
            f"{worst_day[0]} "
            f"({round(worst_day[1],1)} ⭐)\n\n"
        )



    msg += (
        "💡 نصائح:\n"
        "📚 حافظي على التعلم يوميًا.\n"
        "🕌 خلي فيه توازن بين الإنجاز والراحة."
    )


    return msg



if __name__ == "__main__":
    print(get_insights())