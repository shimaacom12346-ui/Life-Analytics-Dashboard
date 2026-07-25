from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

from datetime import datetime
import os
from dotenv import load_dotenv

from database import (
    add_activity,
    get_today_summary,
    get_month_summary
)

from report import create_report
from insights import get_insights

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")



categories = {

    "📚 تعلم وتطوير": [
        "Power BI",
        "Python",
        "SQL",
        "English",
        "قراءة"
    ],

    "🕌 روحانيات": [
        "قرآن",
        "ذكر",
        "صلاة",
        "درس ديني"
    ],

    "🏠 البيت": [
        "تنظيف",
        "طبخ",
        "مساعدة الأسرة"
    ],

    "🏃 صحة": [
        "رياضة",
        "مشي",
        "راحة"
    ],

    "📱 سوشيال": [
        "فيسبوك",
        "ريلز",
        "تصفح"
    ],

    "😴 راحة": [
        "نوم",
        "خروج",
        "استرخاء"
    ]
}



hours = [1,2,3,4,5,6,7,8]



async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "أهلا شيماء 👋\n\n"
        "/add ➕ تسجيل نشاط\n"
        "/today 📅 ملخص اليوم\n"
        "/month 📊 ملخص الشهر\n"
        "/report 📁 التقرير\n"
        "/insights 🧠 التحليل"
    )



async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):

    buttons=[]

    for category in categories:

        buttons.append([
            InlineKeyboardButton(
                category,
                callback_data=f"cat_{category}"
            )
        ])


    await update.message.reply_text(
        "اختاري المجال:",
        reply_markup=InlineKeyboardMarkup(buttons)
    )



async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query


    try:
        await query.answer()
    except:
        pass



    data=query.data



    if data.startswith("cat_"):


        category=data.replace("cat_","")

        context.user_data["category"]=category


        buttons=[]


        for activity in categories[category]:

            buttons.append([
                InlineKeyboardButton(
                    activity,
                    callback_data=f"act_{activity}"
                )
            ])


        await query.edit_message_text(
            "اختاري النشاط:",
            reply_markup=InlineKeyboardMarkup(buttons)
        )




    elif data.startswith("act_"):


        activity=data.replace("act_","")

        context.user_data["activity"]=activity


        buttons=[]


        for h in hours:

            buttons.append([
                InlineKeyboardButton(
                    f"{h} ساعة",
                    callback_data=f"time_{h}"
                )
            ])



        await query.edit_message_text(
            "اختاري عدد الساعات:",
            reply_markup=InlineKeyboardMarkup(buttons)
        )




    elif data.startswith("time_"):


        hours_value=int(
            data.replace("time_","")
        )


        context.user_data["hours"]=hours_value


        buttons=[]


        for r in range(1,6):

            buttons.append([
                InlineKeyboardButton(
                    "⭐"*r,
                    callback_data=f"rate_{r}"
                )
            ])



        await query.edit_message_text(
            "قيّمي يومك ⭐",
            reply_markup=InlineKeyboardMarkup(buttons)
        )





    elif data.startswith("rate_"):


        rating=int(
            data.replace("rate_","")
        )


        now=datetime.now()


        add_activity(

            now.strftime("%Y-%m-%d"),

            now.strftime("%A"),

            context.user_data.get("category"),

            context.user_data.get("activity"),

            context.user_data.get("hours"),

            rating

        )


        await query.edit_message_text(
            "✅ تم تسجيل النشاط والتقييم ⭐"
        )





async def today(update:Update,context:ContextTypes.DEFAULT_TYPE):

    date=datetime.now().strftime("%Y-%m-%d")


    data=get_today_summary(date)


    if not data:

        await update.message.reply_text(
            "لا توجد بيانات اليوم"
        )

        return



    msg="📅 ملخص اليوم\n\n"


    for category,hour in data:

        msg+=f"{category}: {hour} ساعة\n"



    await update.message.reply_text(msg)




async def month(update:Update,context:ContextTypes.DEFAULT_TYPE):

    month=datetime.now().strftime("%Y-%m")


    data=get_month_summary(month)


    msg="📊 ملخص الشهر\n\n"


    for category,hour in data:

        msg+=f"{category}: {hour} ساعة\n"



    await update.message.reply_text(msg)




async def report(update:Update,context:ContextTypes.DEFAULT_TYPE):

    file=create_report()


    await update.message.reply_document(
        document=open(file,"rb"),
        caption="📊 Life Analytics Report"
    )




async def insights(update:Update,context:ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        get_insights()
    )




app=Application.builder().token(TOKEN).build()



app.add_handler(CommandHandler("start",start))

app.add_handler(CommandHandler("add",add))

app.add_handler(CommandHandler("today",today))

app.add_handler(CommandHandler("month",month))

app.add_handler(CommandHandler("report",report))

app.add_handler(CommandHandler("insights",insights))


app.add_handler(CallbackQueryHandler(button))



print("البوت بدأ التشغيل ✅")


app.run_polling()