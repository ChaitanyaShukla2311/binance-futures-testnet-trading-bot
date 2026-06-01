# Binance Futures Testnet Trading Bot

## About the Project

This is a simple Python-based trading bot built for the Binance Futures Testnet (USDT-M).

The bot allows users to place BUY and SELL orders from the command line. It currently supports:

* Market Orders
* Limit Orders
* Basic Stop Order implementation (Bonus)

The project is designed with separate modules for API handling, validation, order execution, and logging to keep the code clean and easy to maintain.

---

## Features

* Place Market Orders
* Place Limit Orders
* Supports BUY and SELL
* Command Line Interface (CLI)
* Input validation
* Logging to a file
* Error handling for invalid inputs and API errors
* Works with Binance Futures Testnet

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
└── .env
```

---

## Requirements

* Python 3.x
* Binance Futures Testnet Account
* Binance Testnet API Key and Secret

---

## Installation

### Clone the repository

```bash
git clone <repository-link>
cd trading_bot
```

### Install required packages

```bash
pip install -r requirements.txt
```

---

## API Configuration

Create a `.env` file in the project folder and add your Binance Testnet credentials:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

---

## Binance Testnet

This project uses the Binance Futures Testnet API:

```text
https://testnet.binancefuture.com
```

No real money is used.

---

## How to Run

### Market Buy Order

```bash
py cli.py BTCUSDT BUY MARKET 0.001
```

### Market Sell Order

```bash
py cli.py BTCUSDT SELL MARKET 0.001
```

### Limit Buy Order

```bash
py cli.py BTCUSDT BUY LIMIT 0.01 50000
```

### Limit Sell Order

```bash
py cli.py BTCUSDT SELL LIMIT 0.01 120000
```

### Stop Order (Bonus)

```bash
py cli.py BTCUSDT SELL STOP 0.01 55000 54000
```

---

## Example Output

```text
SUCCESS! Order Placed.

Order ID: 13704512669
Status: NEW
Executed Qty: 0.0000
Average Price: 0.00
```

---

## Logging

All important events are stored in a log file, including:

* Order requests
* Order responses
* Validation errors
* API errors

This makes it easier to debug issues and track order activity.

---

## Error Handling

The application handles:

* Invalid symbols
* Invalid order types
* Invalid quantities
* Missing limit prices
* Binance API errors
* Connection-related issues

---

## Assumptions

* User has a valid Binance Futures Testnet account.
* API credentials are configured correctly.
* Internet connection is available.
* Orders are placed only on Binance Testnet.

---

## Author

Chaitanya Shukla
