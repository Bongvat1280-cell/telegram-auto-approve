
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
        print("Join request approved")
    except Exception as e:
        print(f"Error: {e}")

def main():
    token = os.environ["BOT_TOKEN"]
    base_url = os.environ["WEBHOOK_URL"].rstrip("/")
    path = os.environ["WEBHOOK_PATH"]

    app = Application.builder().token(token).build()
    app.add_handler(ChatJoinRequestHandler(approve))

    app.run_webhook(
        listen="0.0.0.0",
        port=int(os.environ.get("PORT", "10000")),
        url_path=path,
        webhook_url=f"{base_url}/{path}",
        allowed_updates=["chat_join_request"]
    )

if __name__ == "__main__":
    main()
