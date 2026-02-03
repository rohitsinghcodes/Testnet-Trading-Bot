# 📈 Binance Futures Testnet Trading Bot
A robust Python-based CLI tool designed to execute MARKET and LIMIT orders on the Binance Futures Testnet. Built with modularity in mind for easy extension to advanced algorithmic strategies.

## 🚀 Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/rohitsinghcodes/Testnet-Trading-Bot.git
cd Testnet-Trading-Bot
```
### 2. Environment Configuration
Create a virtual environment to isolate dependencies:

```Bash
# Create environment
python -m venv venv

# Activate (Linux/Mac)
source venv/bin/activate 

# Activate (Windows)
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. API Credentials
Create a .env file in the root directory and add your Binance Testnet API keys:

Code snippet
```
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

## 🛠 Usage & Execution
The bot is operated via cli.py. Use the following command patterns to execute trades.

### Market Order
Execute a trade immediately at the current market price.
```Bash
python cli.py BTCUSDT BUY MARKET 0.01
```

### Limit Order
Set a specific price target for your trade.

```Bash
python cli.py BTCUSDT SELL LIMIT 0.01 45000
```

### Project Structure
```plaintext
MainFolder
├── bot/
│   ├── __init__.py
│   ├── client.py       # API connection logic
│   ├── orders.py       # Order execution logic (Market/Limit)
│   └── utils.py        # Helpers & Formatting
├── cli.py              # Entry point for the application
├── requirements.txt    # Project dependencies
├── bot.log             # Historical execution logs
└── .env                # Private credentials (ignored by git)
```
