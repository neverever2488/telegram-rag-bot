# Telegram RAG Bot

A Telegram bot that lets users upload PDF documents and ask questions about them using RAG (Retrieval-Augmented Generation).

## How It Works

1. User sends a PDF file to the bot
2. Bot processes and indexes the document
3. User asks questions in plain text
4. Bot answers based strictly on the document content

## Tech Stack

- Python
- python-telegram-bot
- LangChain + FAISS
- HuggingFace Embeddings (all-MiniLM-L6-v2)
- Groq API (llama-3.1-8b-instant)

## Setup

1. Clone the repository
2. Install dependencies:
pip install -r requirements.txt
3. Create `.env` file:
TELEGRAM_TOKEN=your_telegram_bot_token
GROQ_API_KEY=your_groq_api_key
4. Run the bot:
python main.py

## Features

- Upload any PDF document
- Ask unlimited questions about the document
- Each user gets their own independent session
- Answers are strictly based on document content
