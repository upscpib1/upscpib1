import asyncio
from telegram import Bot
from pib_ai import get_ai_pib_summary

def split_message(text, max_length=4000):
    """Splits long ChatGPT text blocks into clean sequential bubbles for Telegram."""
    chunks = []
    while len(text) > max_length:
        split_idx = text.rfind("\n", 0, max_length)
        if split_idx == -1:
            split_idx = max_length
        chunks.append(text[:split_idx])
        text = text[split_idx:]
    chunks.append(text)
    return chunks

async def run_cron_broadcast():
    BOT_TOKEN = "8856340123:AAF81LjCt0bPV_Ycx2PoXhUUcXTRjszaUb0"
    TARGET_CHAT_ID = "@upsc_pib_daily"
    
    bot = Bot(token=BOT_TOKEN)
    
    # Trigger the OpenAI rendering workflow
    report = get_ai_pib_summary()
    message_chunks = split_message(report)
    
    for chunk in message_chunks:
        if chunk.strip():
            await bot.send_message(chat_id=TARGET_CHAT_ID, text=chunk, parse_mode="Markdown")

if __name__ == "__main__":
    asyncio.run(run_cron_broadcast())