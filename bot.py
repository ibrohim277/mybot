from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from datetime import datetime
import json

TOKEN = "8261253886:AAG_j9RHMPGe0qPFNhIUs0qtuz0lq9QOoz4"

with open("ramazon_2026.json", "r", encoding="utf-8") as f:
    ramazon_data = json.load(f)

ogiz_yopish_duosi = """
اللّهُمَّ لَكَ صُمْتُ وَعَلَى رِزْقِكَ أَفْطَرْتُ
Allohumma laka sumtu va ‘ala rizqika aftortu.
(Allohim, Sen uchun ro‘za tutdim va Sening rizqing bilan ochildim.)
"""

ogiz_ochish_duosi = """
ذَهَبَ الظَّمَأُ وَابْتَلَّتِ الْعُرُوقُ وَثَبَتَ الأَجْرُ إِنْ شَاءَ اللهُ
Zahaba-zzama'u wabtallatil 'urooqu wa thabata al-ajr insha Allah.
(Qo‘yinglar, ochlik ketdi, tomirlar namlandi va mukofot (savob) barqaror bo‘ldi, agar Xudo xohlasa.)
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌙 Ramazon rasmiy taqvim bot\n\n"
        "/bugun - Bugungi saharlik va iftorlik\n"
        "/duo - Og‘iz yopish va ochish duosi"
    )

async def bugun(update: Update, context: ContextTypes.DEFAULT_TYPE):
    today = datetime.now().strftime("%Y-%m-%d")
    if today in ramazon_data:
        saharlik = ramazon_data[today]["saharlik"]
        iftor = ramazon_data[today]["iftor"]
        text = f"📅 {today}\n\n🌅 Saharlik: {saharlik}\n🌇 Iftorlik: {iftor}"
    else:
        text = "Bugungi sana Ramazon oyiga to‘g‘ri kelmaydi."
    await update.message.reply_text(text)

async def duo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = f"🤲 Og‘iz yopish duosi:\n{ogiz_yopish_duosi}\n\n🤲 Og‘iz ochish duosi:\n{ogiz_ochish_duosi}"
    await update.message.reply_text(text)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("bugun", bugun))
app.add_handler(CommandHandler("duo", duo))
app.run_polling()
