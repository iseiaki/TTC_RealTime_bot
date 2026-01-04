# TTC RealTime Bot 🚍

A Telegram bot that provides real-time bus arrival information for TTC (Tbilisi Transport Company) stops.

## Features

- Query bus arrival times by stop ID
- Real-time arrival information in minutes
- Clean, user-friendly interface with Georgian language support
- Status indicators for buses arriving now or in future minutes

## Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Clone or download this repository
2. Install required packages:
   ```bash
   pip install python-telegram-bot requests python-dotenv
   ```

3. Create a `.env` file in the project root with the following credentials:
   ```
   BOT_TOKEN=your_telegram_bot_token_here
   API_KEY=your_ttc_api_key_here
   COOKIE=your_ttc_cookie_here
   ```

### Getting Credentials

- **BOT_TOKEN**: Create a bot with BotFather on Telegram (@BotFather) and get your token
- **API_KEY**: Obtained from TTC Transit API
- **COOKIE**: Session cookie from TTC website (cookiesession1)

## Usage

Run the bot:
```bash
python bus_bot.py
```

Then in Telegram:
- Send `/start` to see the welcome message
- Send `/<stop_id>` to query a specific bus stop (e.g., `/4320`)

## Project Structure

```
TTC_RealTime_bot/
├── bus_bot.py       # Main bot implementation
├── .env            # Environment variables (credentials)
└── README.md       # This file
```

## Configuration

All sensitive credentials are stored in the `.env` file and should never be committed to version control. Make sure to add `.env` to your `.gitignore` file.

## License

This project is provided as-is for personal use.
