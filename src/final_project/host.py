"""Host class: the owner of one or more places."""


class Host:
    """An owner that earns money from its places and bids for new ones."""

    def __init__(self, host_id, place, city, profits=0):
        self.host_id = host_id
        self.city = city
        self.profits = profits     # money available

        self.area = place.area                # area of its first place
        self.assets = set([place.place_id])   # ids of the places it owns

    def update_profits(self):
        """Add this month's income of every place: rate * occupancy."""
        for place_id in self.assets:
            place = self.city.places[place_id]
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        """Return a list of bids for neighbour places the host can afford."""
        # Opportunities: neighbours of my places that I do not own yet
        opportunities = set()
        for place_id in self.assets:
            place = self.city.places[place_id]
            opportunities.update(place.neighbours)
        opportunities = opportunities - self.assets

        bids = []
        for pid in opportunities:
            place = self.city.places[pid]
            last_step = max(place.price)          # most recent sale
            ask_price = place.price[last_step]

            if self.profits >= ask_price:
                # Original rule (v0): the buyer offers ALL its profits
                bid_price = self.profits
                # Proposed rule (v1): ask price + 10% of the spread
                # bid_price = ask_price + 0.1 * (self.profits - ask_price)

                bid = {
                    'place_id': pid,
                    'seller_id': place.host_id,
                    'buyer_id': self.host_id,
                    'spread': self.profits - ask_price,
                    'bid_price': bid_price,
                }
                bids.append(bid)
        return bids
