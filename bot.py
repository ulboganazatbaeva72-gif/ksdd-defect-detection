import os
import telebot
from predict import modelni_yukla, bashorat_qil

# Token kodga yozilmaydi: muhit o'zgaruvchisidan yoki kiritishdan olinadi
BOT_TOKEN = os.environ.get("BOT_TOKEN") or input("Bot tokenni kiriting: ")
bot = telebot.TeleBot(BOT_TOKEN)

model = modelni_yukla("model.pth")


def tekshir_va_javob(message, file_id):
    fayl_info = bot.get_file(file_id)
    baytlar = bot.download_file(fayl_info.file_path)
    with open("qabul_qilingan_rasm", "wb") as f:
        f.write(baytlar)

    ehtimol = bashorat_qil(model, "qabul_qilingan_rasm")
    if ehtimol > 0.5:
        javob = f"⚠️ NUQSON BOR (ehtimol: {ehtimol*100:.1f}%)"
    else:
        javob = f"✅ Nuqson yo'q (nuqson ehtimoli: {ehtimol*100:.1f}%)"
    bot.reply_to(message, javob)


@bot.message_handler(commands=["start", "help"])
def boshlash(message):
    bot.reply_to(message, "Salom! Mahsulot yuzasining rasmini yuboring (aniqroq natija uchun Fayl sifatida), nuqson bor-yo'qligini aytaman.")


@bot.message_handler(content_types=["photo"])
def rasm_qabul(message):
    tekshir_va_javob(message, message.photo[-1].file_id)


@bot.message_handler(content_types=["document"])
def fayl_qabul(message):
    if message.document.mime_type and message.document.mime_type.startswith("image/"):
        tekshir_va_javob(message, message.document.file_id)
    else:
        bot.reply_to(message, "Iltimos, rasm yuboring.")


print("Bot ishga tushdi.")
bot.infinity_polling()
