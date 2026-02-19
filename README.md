# Binance Futures Testnet Trading Bot

## Overview
This is a simplified trading bot built in Python to place MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## Features
- Supports BUY and SELL
- Supports MARKET and LIMIT orders
- CLI-based input using argparse
- Structured project architecture
- Logging of API requests and responses
- Exception handling

## Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── cli.py
├── requirements.txt
├── .env
├── logs/

## Setup Instructions

1. Clone the repository
2. Create virtual environment:
   python -m venv venv

3. Activate environment (Windows):
   venv\Scripts\activate

4. Install dependencies:
   pip install -r requirements.txt

5. Create a .env file in root directory:

   BINANCE_API_KEY=your_testnet_api_key
   BINANCE_API_SECRET=your_testnet_secret_key

## Usage

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.003

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.003 --price 65000

## Assumptions
- Binance Futures USDT-M Testnet is used
- Exchange minimum notional and price band rules apply
