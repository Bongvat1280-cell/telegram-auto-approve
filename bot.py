import os
from telegram import Update
from telegram.ext import (
    Application,
    ChatJoinRequestHandler,
    ContextTypes
)

async def approve(update: Update, context: ContextTypes.DEFAULT_TYPE):
    request = update.chat_join_request
    try:
        await request.approve()
        print(f"Approved: {request.from_user.id}")
    except Exception as e:
        print(f"Error: {e}")

def main():
    token = os.environ["BOT_TOKEN"]

    app = Application.builder().token(token).build()
    app.add_handler(ChatJoinRequestHandler(approve))

    print("Bot is running...")
    app.run_polling(
        allowed_updates=["chat_join_request"]
    )

if __name__ == "__main__":
    main()
