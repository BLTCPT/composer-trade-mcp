#!/usr/bin/env python3
"""
Portfolio Summary Tool

This script reads portfolio positions from portfolio.json and displays
a summary with current values and gains/losses.

Installation:
    pip install yfinance

Usage:
    python portfolio_summary.py
"""

import json
import sys
from typing import List, Dict

try:
    import yfinance as yf
except ImportError:
    print("Error: yfinance library is not installed.")
    print("Please install it using: pip install yfinance")
    sys.exit(1)


def load_portfolio(filename: str = "portfolio.json") -> List[Dict]:
    """Load portfolio positions from JSON file."""
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
            return data.get('positions', [])
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: {filename} is not valid JSON.")
        sys.exit(1)


def get_current_price(ticker: str) -> float:
    """Fetch current stock price using yfinance."""
    try:
        stock = yf.Ticker(ticker)
        # Get the most recent closing price
        hist = stock.history(period="1d")
        if not hist.empty:
            return hist['Close'].iloc[-1]
        else:
            print(f"Warning: Could not fetch price for {ticker}")
            return 0.0
    except Exception as e:
        print(f"Warning: Error fetching price for {ticker}: {e}")
        return 0.0


def calculate_position_metrics(position: Dict) -> Dict:
    """Calculate current value and gain/loss for a position."""
    ticker = position['ticker']
    shares = position['shares']
    cost_basis = position['cost_basis']

    current_price = get_current_price(ticker)
    current_value = shares * current_price
    total_cost = shares * cost_basis
    gain_loss = current_value - total_cost

    return {
        'ticker': ticker,
        'shares': shares,
        'cost_basis': cost_basis,
        'current_price': current_price,
        'current_value': current_value,
        'gain_loss': gain_loss
    }


def print_summary(positions: List[Dict]):
    """Print formatted portfolio summary table."""
    print("\n" + "=" * 90)
    print("PORTFOLIO SUMMARY")
    print("=" * 90)
    print(f"{'Ticker':<8} {'Shares':>8} {'Cost Basis':>12} {'Current Price':>14} {'Current Value':>14} {'Gain/Loss':>14}")
    print("-" * 90)

    total_value = 0.0
    total_gain_loss = 0.0

    metrics = []
    for position in positions:
        metric = calculate_position_metrics(position)
        metrics.append(metric)

    for metric in metrics:
        total_value += metric['current_value']
        total_gain_loss += metric['gain_loss']

        gain_loss_str = f"${metric['gain_loss']:,.2f}"
        if metric['gain_loss'] >= 0:
            gain_loss_str = f"+{gain_loss_str}"

        print(f"{metric['ticker']:<8} {metric['shares']:>8} "
              f"${metric['cost_basis']:>11,.2f} "
              f"${metric['current_price']:>13,.2f} "
              f"${metric['current_value']:>13,.2f} "
              f"{gain_loss_str:>14}")

    print("-" * 90)

    total_gain_loss_str = f"${total_gain_loss:,.2f}"
    if total_gain_loss >= 0:
        total_gain_loss_str = f"+{total_gain_loss_str}"

    print(f"{'TOTAL':<8} {'':<8} {'':<12} {'':<14} "
          f"${total_value:>13,.2f} "
          f"{total_gain_loss_str:>14}")
    print("=" * 90)
    print()


def main():
    """Main function to run portfolio summary."""
    positions = load_portfolio()

    if not positions:
        print("No positions found in portfolio.json")
        return

    print(f"Loading portfolio data for {len(positions)} position(s)...")
    print_summary(positions)


if __name__ == "__main__":
    main()
