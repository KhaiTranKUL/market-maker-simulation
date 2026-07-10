# Market Maker Simulation

A Python simulation of an inventory-aware market-making algorithm, modeling how a market maker dynamically adjusts bid-ask quotes in response to inventory risk under stochastic price movements.

## Overview

Market makers profit from the bid-ask spread but take on risk when their inventory drifts too far from zero. This project simulates a simplified market-making strategy that:

- Quotes bid/ask prices around a fair value that skew based on current inventory (buying more inventory pushes quotes down, selling pushes them up — a classic inventory-management technique)
- Processes 2,000 simulated time steps of random client order flow (buy/sell) against a fair value that follows a random walk
- Tracks and visualizes PnL, inventory, and spread evolution over time

## How it works

The `MarketMaker` class maintains:
- A **fair value** that updates each step via a small random price shock (simulating market movement)
- A **quoting function** that computes bid/ask prices, skewed by an inventory penalty term to discourage the position from growing too large
- **Cash and inventory tracking** as simulated clients randomly buy or sell against the maker's quotes
- **Mark-to-market PnL**, computed as cash plus the value of current inventory at fair value

## Key concepts demonstrated

- Inventory risk management via quote skewing
- Monte Carlo simulation of stochastic price processes
- PnL attribution and risk visualization
- Object-oriented design for simulating trading systems

## Tech stack

- Python (NumPy, Pandas, Matplotlib)
- Object-oriented simulation design

## Sample output

The notebook produces three time-series plots:
1. **PnL over time** — mark-to-market profit/loss evolution
2. **Inventory over time** — how far the position drifts from flat (0)
3. **Bid-ask spread over time** — how the effective spread behaves as inventory grows

Final PnL and maximum inventory reached are printed at the end of the run.

## Run it

**Locally:**
```bash
pip install numpy pandas matplotlib
jupyter notebook market_maker_simulation.ipynb
```

**Or open directly in Google Colab:**

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/KhaiTranKUL/market-maker-simulation/blob/main/market_maker_simulation.ipynb)

## Possible extensions

- Add adverse selection modeling (informed vs. uninformed order flow)
- Compare against a static-spread (non-adaptive) baseline strategy
- Add transaction cost / latency effects
- Optimize inventory penalty and base spread via backtesting on real tick data

## Author

Khai Tran — [GitHub](https://github.com/KhaiTranKUL)
