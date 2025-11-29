# -----------------------------
# Render Hosting Version (Worker)
# Admin Finder Bot
# -----------------------------
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, ChatMemberHandler, ContextTypes
import logging

logging.basicConfig(level=logging.INFO)

# ENV variables from Render dashboard
BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID"))

async def admin_change(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.my_chat_member.chat
    new_status = update.my_chat_member.new_chat_member.status

    if new_status == "administrator":
        message = (
            f"✅ **Bot added as ADMIN in channel**\n"
            f"📌 **Channel:** {chat.title}\n"
            f"🆔 **ID:** `{chat.id}`"
        )

        # Save inside Render logs file
        with open("admin_channels.txt", "a") as f:
            f.write(f"{chat.title} | {chat.id}\n")

        # Send DM to you
        await context.bot.send_message(
            OWNER_ID,
            message,
            parse_mode="Markdown"
        )

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(ChatMemberHandler(admin_change, ChatMemberHandler.MY_CHAT_MEMBER))

if __name__ == "__main__":
    print("Bot running on Render…")
    app.run_polling()