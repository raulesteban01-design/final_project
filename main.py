"""Run the Airbnb market simulation and save graph1 and graph2."""
import random

import matplotlib.pyplot as plt
import pandas as pd

from final_project.city import City

# Fixed seed: the results are the same every time we run the code
random.seed(42)

area_rates = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}

city = City(size=10, area_rates=area_rates)
city.initialize()

# Bidding rule that is active in host.py: "v0" original, "v1" proposed
version = "v0"


def save_prices(city, prices):
    """Save the last sale price of every place (used for graph 2)."""
    for place in city.places:
        last_step = max(place.price)
        prices.append({'year': city.step // 12,
                       'area': place.area,
                       'price': place.price[last_step]})


# Iterations: 15 years = 180 months
prices = []
save_prices(city, prices)          # year 0
n_sales = 0
for month in range(180):
    transactions = city.iterate()
    n_sales += len(transactions)
    if city.step % 12 == 0:        # once a year
        save_prices(city, prices)

print("Months simulated:", city.step)
print("Number of sales:", n_sales)

# Wealth of each host = profits + last sale price of the places it owns
wealth = []
for host in city.hosts:
    total = host.profits
    for place_id in host.assets:
        place = city.places[place_id]
        total += place.price[max(place.price)]
    wealth.append({'host_id': host.host_id, 'area': host.area,
                   'wealth': total})
wealth = pd.DataFrame(wealth).sort_values('wealth')

colors = {0: 'tab:green', 1: 'tab:orange', 2: 'tab:purple', 3: 'tab:pink'}
names = {0: '0 bottom-left (100-200)', 1: '1 bottom-right (50-250)',
         2: '2 top-left (250-350)', 3: '3 top-right (150-450)'}

# Graph 1: wealth of every host, sorted, coloured by area of origin
fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(range(len(wealth)), wealth['wealth'] / 1e6,
       color=wealth['area'].map(colors))
for area in names:
    ax.bar(0, 0, color=colors[area], label=names[area])   # for the legend
ax.set_title("Wealth of each host after 15 years (180 months)")
ax.set_xlabel("Hosts, sorted from smallest to largest wealth")
ax.set_ylabel("Wealth = profits + value of its places (millions)")
ax.set_xticks([])
ax.legend(title="Area of origin (nightly rate)")
plt.savefig("reports/graph1.png")
plt.close()

# Graph 2: average price of the places of each area, year by year
prices = pd.DataFrame(prices)
price_table = pd.pivot_table(prices, index='year', columns='area',
                             values='price', aggfunc='mean') / 1e6

fig, ax = plt.subplots(figsize=(12, 6))
for area in names:
    # How many times the price has grown since year 0
    growth = price_table[area].iloc[-1] / price_table[area].iloc[0]
    ax.plot(price_table.index, price_table[area], marker='o',
            color=colors[area], label=f"{names[area]}: x{growth:.0f}")
ax.set_title(f"Rule {version}: average price of a place in each area\n"
             "(the rent income never changes, but prices go up)")
ax.set_xlabel("Year")
ax.set_ylabel("Average last sale price (millions)")
ax.legend(title="Area: times the price has grown")
ax.text(0.3, ax.get_ylim()[1] * 0.6, f"Number of sales: {n_sales}")
plt.savefig(f"reports/graph2_{version}.png")
plt.close()
