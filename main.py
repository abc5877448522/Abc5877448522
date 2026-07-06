import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_USERNAME = os.getenv("CHANNEL_USERNAME")
GROUP_INVITE_LINK = os.getenv("GROUP_INVITE_LINK")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📢 공지 채널 가입", url=f"https://t.me/{CHANNEL_USERNAME.replace('@','')}")],
        [InlineKeyboardButton("✅ 가입 확인", callback_data="check")]
    ]

    await update.message.reply_text(
        "안녕하세요!\n\n먼저 공지 채널에 가입한 뒤 '가입 확인' 버튼을 눌러 주세요.",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    member = await context.bot.get_chat_member(
        CHANNEL_USERNAME,
        query.from_user.id,
    )

    if member.status in ["member", "administrator", "creator"]:
        await query.message.reply_text(
            f"✅ 가입이 확인되었습니다.\n\n스터디 그룹 입장:\n{GROUP_INVITE_LINK}"
        )
    else:
        await query.answer(
            "먼저 공지 채널에 가입해 주세요.",
            show_alert=True,
        )


app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(check))

app.run_polling()
