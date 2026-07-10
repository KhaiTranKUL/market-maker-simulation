import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)

class MarketMaker:
    def __init__(self, fair_value=100, base_spread=0.10,
                 inventory_penalty=0.01, max_inventory=50):
        self.fair_value = fair_value
        self.base_spread = base_spread
        self.inventory_penalty = inventory_penalty
        self.max_inventory = max_inventory
        self.inventory = 0
        self.cash = 0
        self.pnl_history = []
        self.spread_history = []

    def quote(self):
        # Adjust spread and midpoint based on inventory
        inventory_adjustment = self.inventory_penalty * self.inventory
        bid = self.fair_value - self.base_spread/2 - inventory_adjustment
        ask = self.fair_value + self.base_spread/2 - inventory_adjustment
        return bid, ask

    def update_fair_value(self, price_change):
        self.fair_value += price_change

    def execute_trade(self, direction, size=1):
        bid, ask = self.quote()
        if direction == 'buy':
            # Client buys at ask
            self.cash += ask * size
            self.inventory -= size
        elif direction == 'sell':
            # Client sells at bid
            self.cash -= bid * size
            self.inventory += size

    def mark_to_market(self):
        return self.cash + self.inventory * self.fair_value

# Simulate market making
mm = MarketMaker()
n_steps = 2000
pnl_series = []
inventory_series = []
spread_series = []

for i in range(n_steps):
    price_change = np.random.normal(0, 0.05)
    mm.update_fair_value(price_change)

    # Random client order flow
    if np.random.random() > 0.5:
        mm.execute_trade('buy')
    else:
        mm.execute_trade('sell')

    pnl_series.append(mm.mark_to_market())
    inventory_series.append(mm.inventory)
    bid, ask = mm.quote()
    spread_series.append(ask - bid)

# Plot results
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12, 10))
pd.Series(pnl_series).plot(ax=ax1, color='#00D4FF')
ax1.set_title('Market Maker PnL Over Time')
pd.Series(inventory_series).plot(ax=ax2, color='#00D4FF')
ax2.axhline(0, color='white', linestyle='--', alpha=0.5)
ax2.set_title('Market Maker Inventory Over Time')
pd.Series(spread_series).plot(ax=ax3, color='#00D4FF')
ax3.set_title('Bid-Ask Spread Over Time')
plt.tight_layout()
plt.show()

final_pnl = pnl_series[-1]
max_inventory = max(abs(i) for i in inventory_series)
print(f'Final PnL: {final_pnl:.2f}')
print(f'Max Inventory Reached: {max_inventory}')