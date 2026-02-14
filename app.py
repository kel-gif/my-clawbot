import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("你好！你的雲端 Clawbot 已上線，隨時準備計算 CNC 參數。")

# 從雲端環境變數讀取 Token
token = os.environ.get("TELEGRAM_TOKEN")
app = ApplicationBuilder().token(token).build()
app.add_handler(CommandHandler("start", hello))

if __name__ == "__main__":
    app.run_polling()
