# Portfolio Summary Tool

A Python script that tracks your stock portfolio and displays current values, gains, and losses in real-time.

## Overview

The Portfolio Summary Tool reads your portfolio positions from a JSON file, fetches current stock prices using the yfinance library, and displays a comprehensive summary including:

- Current stock prices
- Current value of each position
- Gain/loss for each position
- Total portfolio value
- Total portfolio gain/loss

## Features

- 📊 Real-time stock price fetching via Yahoo Finance
- 💰 Automatic gain/loss calculation
- 📈 Clean, formatted summary table
- 🔄 Easy-to-update JSON configuration

## Requirements

- Python 3.6 or higher
- yfinance library

## Installation

1. **Clone or navigate to this repository**

2. **Install the required dependency:**

```bash
pip install yfinance
```

## Setup

### Prepare Your Portfolio File

Create or edit the `portfolio.json` file in the same directory as the script. The file should have the following structure:

```json
{
  "positions": [
    {
      "ticker": "AAPL",
      "shares": 10,
      "cost_basis": 100.0
    },
    {
      "ticker": "MSFT",
      "shares": 5,
      "cost_basis": 200.0
    },
    {
      "ticker": "GOOG",
      "shares": 2,
      "cost_basis": 1500.0
    }
  ]
}
```

**Field Descriptions:**
- `ticker`: Stock ticker symbol (e.g., "AAPL" for Apple Inc.)
- `shares`: Number of shares owned
- `cost_basis`: Price per share at which you purchased the stock

### Sample Portfolio

A sample `portfolio.json` file is included in this repository with the following positions:
- **AAPL** (Apple Inc.): 10 shares at $100.00 per share
- **MSFT** (Microsoft Corporation): 5 shares at $200.00 per share
- **GOOG** (Alphabet Inc.): 2 shares at $1,500.00 per share

You can modify this file to track your own portfolio positions.

## Usage

Run the script from the command line:

```bash
python portfolio_summary.py
```

Or make it executable and run directly:

```bash
chmod +x portfolio_summary.py
./portfolio_summary.py
```

## Example Output

```
Loading portfolio data for 3 position(s)...

==========================================================================================
PORTFOLIO SUMMARY
==========================================================================================
Ticker     Shares   Cost Basis  Current Price  Current Value     Gain/Loss
------------------------------------------------------------------------------------------
AAPL           10      $100.00        $195.71       $1,957.10       +$957.10
MSFT            5      $200.00        $378.91       $1,894.55       +$894.55
GOOG            2    $1,500.00        $142.23         $284.46      -$2,715.54
------------------------------------------------------------------------------------------
TOTAL                                             $4,136.11        -$863.89
==========================================================================================
```

## How It Works

1. **Load Portfolio**: The script reads your positions from `portfolio.json`
2. **Fetch Prices**: Uses the yfinance library to retrieve current stock prices from Yahoo Finance
3. **Calculate Metrics**: Computes current value (shares × current price) and gain/loss for each position
4. **Display Summary**: Prints a formatted table showing all positions with totals

## Troubleshooting

### yfinance Not Found

If you see an error about yfinance not being installed:

```bash
pip install yfinance
```

### Cannot Fetch Stock Price

If the script cannot fetch a price for a ticker:
- Check that the ticker symbol is correct
- Ensure you have an internet connection
- Verify that the stock is traded on a major exchange supported by Yahoo Finance

### portfolio.json Not Found

Make sure `portfolio.json` exists in the same directory as the script.

## Customization

You can modify `portfolio_summary.py` to:
- Change the output format
- Add additional metrics (percentage gains, market cap, etc.)
- Export data to CSV or other formats
- Schedule automatic portfolio updates

## Data Source

Stock price data is provided by Yahoo Finance through the yfinance library. Prices are typically delayed by 15-20 minutes during market hours, with the most recent closing price shown.

## License

This script is provided as-is for personal portfolio tracking purposes.

## Notes

- Stock prices are fetched in real-time from Yahoo Finance
- The script uses the most recent available price (latest close)
- Ensure your portfolio.json file is properly formatted JSON
- This tool is for informational purposes only and should not be considered financial advice
