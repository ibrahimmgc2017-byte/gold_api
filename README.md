
A lightweight Python script that fetches live gold prices (`XAU/USD`) and real-time currency exchange rates to calculate the price of **24K** and **21K** gold per gram in **Egyptian Pounds (EGP)** and **Saudi Riyals (SAR)**.

## Features
- Fetches the latest global gold spot price per ounce (`XAU`) from [Gold-API](https://api.gold-api.com/price/XAU).
- Converts the price from troy ounce (`31.1035g`) to per-gram prices for both **24K** and **21K** (`87.5%` purity).
- Retrieves live `USD` to `EGP` and `SAR` exchange rates from [ExchangeRate-API](https://open.er-api.com/v6/latest/USD).
- Outputs clean, rounded results directly to the terminal.

## Prerequisites
- Python 3.x
- `requests` library

Install the required dependency:
```bash
pip install requests
