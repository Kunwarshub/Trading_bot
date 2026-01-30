🚀 Binance Futures Trading Bot (Testnet)

A Python-based CLI application that places Market and Limit orders on Binance Futures Testnet (USDT-M).
The project demonstrates clean code structure, API integration, logging, validation, and error handling.

📌 Features

✅ Place Market and Limit orders

✅ Supports BUY / SELL

✅ Works with Binance Futures Testnet

✅ CLI-based user interaction

✅ Input validation

✅ Error handling

✅ Logging of API requests & responses

✅ Modular and reusable code structure

✅ Bonus: Enhanced CLI experience

🧱 Project Structure
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API wrapper
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Logging setup
│
├── cli.py                 # CLI entry point
├── .env                   # API keys (not committed)
├── requirements.txt
├── README.md
├── logs/
│   └── bot.log

⚙️ Setup Instructions
1️⃣ Clone the repository
git clone <your-repo-url>
cd trading_bot

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Create .env file

Create a .env file in the root directory:

BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_secret_key


⚠️ These must be Testnet API keys, not real Binance keys.

4️⃣ Get Testnet API Keys

Go to: https://demo.binance.com

Login

Open API Management

Create API Key

Add funds using Faucet

▶️ Running the Application
Start the CLI
python cli.py

Example Inputs
Enter Symbol (e.g. BTCUSDT): BTCUSDT
Side (BUY / SELL): BUY
Order Type (MARKET / LIMIT): MARKET
Quantity: 0.02

📈 Supported Orders
✅ Market Order

Executes instantly at market price.

✅ Limit Order

Placed at a specific price and waits until filled.

📊 Example Output
ORDER PLACED SUCCESSFULLY
Order ID: 12040286494
Status: FILLED
Executed Qty: 0.02
Avg Price: 83224.3

📝 Logging

All API requests and responses are logged to:

logs/bot.log


Includes:

Order request details

API responses

Errors (if any)

🧠 Validation & Error Handling

Validates:

Symbol

Order type

Quantity

Price (for LIMIT orders)

Handles:

API errors

Timestamp sync issues

Invalid inputs

Network errors

🧪 Testing

✔ Market order tested
✔ Limit order tested
✔ Orders verified in Binance Futures Testnet UI
✔ Logs verified
✔ Error handling tested

📌 Notes

Uses Binance Futures Testnet

No real funds involved

Market orders on testnet may not always fill instantly due to low liquidity

All behavior is expected and documented

⭐ Bonus Implemented

✅ Enhanced CLI UX

Interactive prompts

User-friendly flow

Cleaner experience compared to raw CLI arguments