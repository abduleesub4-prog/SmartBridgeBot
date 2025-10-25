from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import logging

# Replace with your actual bot token from BotFather
BOT_TOKEN = "8465648059:AAFZ1OwoCZIrgsILejRZh7nAwyUil1Q_UfM"

# Replace with your Telegram user ID (get it from @userinfobot)
ADMIN_ID = 5039421709

# Dictionary to store verified members
verified_members = {}

# Enable logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to SmartBridge Alertness System.\nPlease submit your appointment letter and ID using /submit."
    )

# /submit command
async def submit(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Please upload your appointment letter and ID photo now.")

# Handle document or photo uploads
async def handle_upload(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    file = update.message.document or update.message.photo
    if file:
        await update.message.reply_text("✅ Document received. Awaiting admin approval.")
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"📥 New document from @{user.username} (ID: {user.id}).\nUse /approve {user.id} to verify."
        )

# /approve command (admin only)
async def approve(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        await update.message.reply_text("❌ Only the admin can approve members.")
        return
    try:
        user_id = int(context.args[0])
        verified_members[user_id] = True
        await context.bot.send_message(chat_id=user_id, text="✅ You’ve been verified and added to the alert system.")
        await update.message.reply_text(f"✅ User {user_id} approved.")
    except:
        await update.message.reply_text("⚠️ Usage: /approve <user_id>")

# /status command
async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🌉 Bridge Status: Normal\nWater level safe.")

# Main function
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("submit", submit))
    app.add_handler(CommandHandler("approve", approve))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(MessageHandler(filters.Document.ALL | filters.PHOTO, handle_upload))

    app.run_polling()

if __name__ == "__main__":
    main()
