import os
from io import BytesIO

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    ContextTypes,
    filters,
)

from caption_model import generate_caption_from_bytes  # our shared function


TELEGRAM_TOKEN = "TOKEN"  # or hardcode for testing


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hi! 👋 Send me a photo and I'll caption it for you."
    )


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message

    if not message.photo:
        await message.reply_text("Please send an image as a photo, not as a file.")
        return

    # Telegram sends photos in several sizes – get the highest resolution
    photo = message.photo[-1]

    # Download image into memory
    file = await photo.get_file()
    bio = BytesIO()
    await file.download_to_memory(out=bio)
    image_bytes = bio.getvalue()

    await message.reply_text("🧠 Thinking of a caption...")

    try:
        caption = generate_caption_from_bytes(image_bytes)
        await message.reply_text(f"📷 Caption:\n\n{caption}")
    except Exception as e:
        await message.reply_text("Oops, something went wrong while generating caption.")
        print("Error:", e)


def main():
    if not TELEGRAM_TOKEN:
        raise RuntimeError("Please set TELEGRAM_TOKEN env variable.")

    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    # /start command
    app.add_handler(CommandHandler("start", start))

    # Handle incoming photos
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

    print("Telegram bot running...")
    app.run_polling()


if __name__ == "__main__":
    main()
