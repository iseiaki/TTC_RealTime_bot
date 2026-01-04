import logging
import requests
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# --- Configuration ---
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
API_KEY = os.getenv("API_KEY")
COOKIE = os.getenv("COOKIE")

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def fetch_bus_data(stop_id: str):
    url = f"https://transit.ttc.com.ge/pis-gateway/api/v2/stops/1:{stop_id}/arrival-times"
    params = {"locale": "ka", "ignoreScheduledArrivalTimes": "false"}
    headers = {
        "Accept": "*/*",
        "Cookie": COOKIE,
        "X-Api-Key": API_KEY,
        "User-Agent": "Mozilla/5.0"
    }
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        logging.error(f"Error fetching data: {e}")
        return None

def format_bus_arrival(data, stop_id):
    if not data:
        return f"<b>📍 გაჩერება: {stop_id}</b>\n\n❌ ინფორმაცია ვერ მოიძებნა."
    
    # Header with a clean look
    message = f"<b>📍 გაჩერება: {stop_id}</b>\n"
    message += f"<code>{'='*25}</code>\n\n"
    
    for bus in data:
        short_name = bus.get("shortName", "??")
        headsign = bus.get("headsign", "მიმართულება უცნობია")
        arrival = bus.get("realtimeArrivalMinutes", 0)
        
        # Logic for arrival text
        if arrival == 0:
            time_str = "● ახლა"
        elif arrival == 1:
            time_str = "1 წუთი"
        else:
            time_str = f"{arrival} წუთი"

        # Using 🚌 and ➡️ for a modern transit feel
        # <code> tags make the bus number mono-spaced for better alignment
        message += f"🚌 <b><code> {short_name.ljust(3)} </code></b> ➡️ {headsign}\n"
        message += f"<b>⏱ {time_str}</b>\n"
        message += f"<code>{'-'*25}</code>\n"
    
    return message

async def handle_stop_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text.startswith('/') and text[1:].isdigit():
        stop_id = text[1:]
        
        # Initial status message
        status_msg = await update.message.reply_text("🔄 <i>ინფორმაცია იტვირთება...</i>", parse_mode='HTML')
        
        data = await fetch_bus_data(stop_id)
        formatted_text = format_bus_arrival(data, stop_id)
        
        # Edit the status message with the actual result
        await status_msg.edit_text(formatted_text, parse_mode='HTML')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "<b>მოგესალმებით! 🚍</b>\n\n"
        "TTC Live-ბოტი დაგეხმარებათ გაიგოთ ავტობუსების მოსვლის დრო.\n\n"
        "გამოიყენეთ: <b>/გაჩერების_ID</b>\n"
        "მაგალითად: <code>/4320</code>"
    )
    await update.message.reply_text(welcome_text, parse_mode='HTML')

def main():
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.COMMAND & filters.Regex(r'^/\d+$'), handle_stop_query))
    
    print("Bot started...")
    application.run_polling()

if __name__ == "__main__":
    main()