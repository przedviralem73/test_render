import logging
import os

from telegram import ReplyParameters, Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    chat = update.effective_chat

    if message is None or chat is None:
        return

    await context.bot.copy_message(
        chat_id=chat.id,
        from_chat_id=chat.id,
        message_id=message.message_id,
        reply_parameters=ReplyParameters(message_id=message.message_id),
    )


def main() -> None:
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    public_url = os.environ["RENDER_EXTERNAL_URL"].rstrip("/")
    webhook_secret = os.environ["TELEGRAM_WEBHOOK_SECRET"]
    port = int(os.environ.get("PORT", "10000"))

    application = Application.builder().token(token).build()
    application.add_handler(
        MessageHandler(filters.ALL & ~filters.StatusUpdate.ALL, echo)
    )

    application.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path="telegram",
        webhook_url=f"{public_url}/telegram",
        secret_token=webhook_secret,
    )


if __name__ == "__main__":
    main()
