python-binance
python-dotenv

# Binance Futures Testnet Trading Bot

## Overview

This project implements a **Python-based trading bot** that interacts with the **Binance Futures Testnet API**.
The bot allows users to place **Market** and **Limit** orders through a **Command Line Interface (CLI)** and an optional **Streamlit web interface**.

The goal of this project is to demonstrate:

* Clean project structure
* API integration with Binance Futures Testnet
* CLI-based interaction
* Logging and error handling
* Input validation
* Optional lightweight UI (Streamlit)

---

# Features

* Place **Market Orders**
* Place **Limit Orders**
* Supports **BUY and SELL**
* CLI interface using `argparse`
* Input validation
* Logging of API requests and responses
* Exception handling
* **Streamlit Web UI (Bonus Feature)**

---

# Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── streamlit_app.py
├── requirements.txt
├── README.md
└── bot.log
```

---

# Setup Instructions

### 1️⃣ Clone the Repository

```
git clone <your_repository_url>
cd trading_bot
```

---

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Add Binance Testnet API Keys

Create a `.env` file in the root directory:

```
API_KEY=your_api_key
API_SECRET=your_api_secret
```

These keys can be generated from:

https://testnet.binancefuture.com

---

# Running the CLI Trading Bot

### Market Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

### Limit Order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 100000
```

---

# Running the Streamlit Web UI

Run:

```
streamlit run streamlit_app.py
```

Open in browser:

```
http://localhost:8501
```

The UI allows users to:

* Enter trading symbol
* Select BUY / SELL
* Choose order type
* Enter quantity and price
* Submit orders to Binance Futures Testnet

---

# Logging

All API requests, responses, and errors are logged in:

```
bot.log
```

This helps with debugging and tracking trading activity.

---

# Assumptions

* Binance Futures Testnet account is created
* API keys are configured correctly
* Minimum order notional follows Binance Futures rules
* Testnet liquidity may delay order execution

---

# Technologies Used

* Python 3
* Binance Futures Testnet API
* python-binance library
* Streamlit (for UI)
* argparse (CLI interface)
