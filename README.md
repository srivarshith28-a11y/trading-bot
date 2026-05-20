# Binance Futures Testnet Trading Bot

Python CLI application for placing MARKET and LIMIT orders on Binance USDT-M Futures Testnet.

This project is for testnet/demo trading only. Do not use real Binance production API keys.

## Features

- Places MARKET and LIMIT orders on Binance Futures Testnet
- Supports BUY and SELL sides
- Validates CLI input before sending orders
- Logs API requests, responses, and errors to `logs/trading_bot.log`
- Separates CLI, validation, order logic, and API client code

## Project Structure

```text
trading-bot/
  bot/
    __init__.py
    client.py
    orders.py
    validators.py
    logging_config.py
  cli.py
  README.md
  requirements.txt
  .env.example
```

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies. This project uses only Python standard library modules, so this command is optional:

```powershell
pip install -r requirements.txt
```

Create a `.env` file by copying `.env.example`:

```powershell
copy .env.example .env
```

Update `.env` with your Binance Futures Testnet API credentials:

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_secret_key_here
BINANCE_BASE_URL=https://testnet.binancefuture.com
```

## Binance Testnet Setup

1. Register or sign in to Binance Futures Testnet.
2. Generate API credentials.
3. Use only the testnet base URL:

```text
https://testnet.binancefuture.com
```

## Usage

Run a MARKET order:

```powershell
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Run a LIMIT order:

```powershell
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

## Output

The CLI prints:

- Order request summary
- Order response details
- Success or failure message

Important response fields include:

- `orderId`
- `status`
- `executedQty`
- `avgPrice`

## Logging

Logs are written to:

```text
logs/trading_bot.log
```

The log file records API requests, Binance responses, and errors.

For submission, include a log file showing at least:

- One MARKET order
- One LIMIT order

## Assumptions

- The bot is built for Binance USDT-M Futures Testnet.
- Symbols use Binance futures format, for example `BTCUSDT`.
- LIMIT orders use `GTC` time in force.
- API keys are stored locally in `.env` and are not committed to GitHub.
