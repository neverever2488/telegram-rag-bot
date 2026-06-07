import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from rag import build_index, answer_question
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO)

user_indexes = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Hello! I'm a RAG Document Assistant.\n\n"
        "📄 Send me a PDF file and I'll answer any questions about it."
    )

async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    file = await update.message.document.get_file()
    
    os.makedirs("uploaded_docs", exist_ok=True)
    pdf_path = f"uploaded_docs/{user_id}.pdf"
    await file.download_to_drive(pdf_path)
    
    await update.message.reply_text("⏳ Processing your document, please wait...")
    
    index = build_index(pdf_path)
    user_indexes[user_id] = index
    
    await update.message.reply_text("✅ Document processed! Now ask me anything about it.")

async def handle_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    
    if user_id not in user_indexes:
        await update.message.reply_text("📄 Please send me a PDF document first.")
        return
    
    question = update.message.text
    await update.message.reply_text("🔍 Searching for answer...")
    
    answer = answer_question(user_indexes[user_id], question)
    await update.message.reply_text(answer)

def main():
    token = os.getenv("TELEGRAM_TOKEN")
    app = Application.builder().token(token).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Document.PDF, handle_document))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_question))
    
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
