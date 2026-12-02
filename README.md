# Final Project – Programming I

Group members:
- Raúl Esteban (raulesteban01-design)
- David Belmonte (Bema1147)
- Julia Cortés (juliacortes02-lab)
- M. Victoria Fradera (mavictoriafradera01-cmyk)

Datasets:
- Dataset 1 (Barcelona, 17 Sep 2026): https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz
- Dataset 2 (Madrid, 17 Sep 2026): https://data.insideairbnb.com/spain/comunidad-de-madrid/madrid/2026-09-17/data/listings.csv.gz

Both files download as `listings.csv.gz`. Save them in `data/` as `barcelona_listings.csv.gz` and `madrid_listings.csv.gz`.

How to run:
```
conda env create -f environment.yml
conda activate final_pot
pip install -e .
python main.py
```
`main.py` saves `reports/graph1.png` and `reports/graph2_v0.png`. The notebook `notebooks/part2.ipynb` saves `reports/graph3.png`.

To get `graph2_v1.png`: in `src/final_project/host.py` comment the original rule, uncomment the proposed rule, set `version = "v1"` in `main.py` and run `python main.py` again.

Part 1:
- We would change the rule "the buyer offers all its profits" (`bid_price = self.profits`) to "the buyer offers the ask price plus 10% of the spread" (`bid_price = ask_price + 0.1 * (self.profits - ask_price)`).
- Our proposed graph illustrates that, with the original rule, the average price of a place grows 22 to 51 times in 15 years, although the rent income never changes.
- This adjustment aims to keep sale prices close to the asking price. With the new rule prices grow only 2 to 5 times and there are more sales (2006 instead of 433).
- In conclusion, we would change this rule because no real buyer pays all its money for a flat: prices should depend on what the flat earns, not on how much money the buyer has.

Part 2:
- We based our work on the datasets of Barcelona and Madrid (Inside Airbnb, 17 September 2026).
- Our main variables of interest were `calculated_host_listings_count` (number of listings of the host in the city) and `room_type`.
- We narrowed our scope to active listings (at least one review in the last 12 months) that are entire homes or private rooms.
- The graph reveals that only about 1 in 5 active entire homes belongs to a host with one listing, while more than a third belong to hosts with 20 or more listings (38% in Barcelona, 34% in Madrid). Private rooms are much less concentrated.
