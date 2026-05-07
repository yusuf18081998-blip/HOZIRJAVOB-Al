from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import requests

BOT_TOKEN = "TOKEN"
API_KEY = "OPENROUTER_API_KEY"

SYSTEM = """
Sen HozirJavob nomli kuchli o'zbek AI botsan.
Do'stona, aqlli va tez javob berasan.
Har doim o'zbek tilida javob ber.
"""

def ask_ai(text):
    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://t.me/HozirJavob_bot",
                "X-Title": "HozirJavob"
            },
            json={
                "model": "openai/gpt-4o-mini",
                "messages": [
                    {"role": "system", "content": SYSTEM},
                    {"role": "user", "content": text}
                ]
            },
            timeout=30
        )

        data = response.json()
        print("API javob:", data)

        if "error" in data:
            print("API xatolik:", data["error"])
            return None

        return data["choices"][0]["message"]["content"]

    except requests.exceptions.Timeout:
        print("Timeout xatolik")
        return None
    except Exception as e:
        print("ask_ai xatolik:", e)
        return None


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚡ HozirJavob AI ishga tushdi!\n\n"
        "Menga istalgan savol yuboring, javob beraman! 🚀"
    )


async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    msg = await update.message.reply_text("⚡ O'ylayapman...")

    answer = ask_ai(text)

    if answer:
        await msg.edit_text(answer)
    else:
        await msg.edit_text(
            "❌ Xatolik yuz berdi. Iltimos qaytadan urinib ko'ring."
        )


app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

print("HozirJavob ishladi 🚀")
app.run_polling()