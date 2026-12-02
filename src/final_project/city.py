"""City class: the grid of places, the hosts and the market."""
import pandas as pd

from final_project.host import Host
from final_project.place import Place


class City:
    """The simulation: creates places and hosts and clears the market."""

    def __init__(self, size, area_rates):
        self.size = size
        self.area_rates = area_rates
        self.step = 0

    def initialize(self):
        """Create one place per cell and one host for each place."""
        n = self.size
        places = [Place(place_id=x, host_id=x, city=self)
                  for x in range(n*n)]
        _ = [place.setup() for place in places]
        self.places = places
        hosts = [Host(host_id=x, place=places[x], city=self)
                 for x in range(n*n)]
        self.hosts = hosts

    def approve_bids(self, bids):
        """Approve the best bids: one purchase per buyer, one sale per place."""
        if len(bids) == 0:
            return []

        # Best bids first (largest spread)
        bids_df = pd.DataFrame(bids)
        bids_df = bids_df.sort_values('spread', ascending=False)

        buyers = []
        places_sold = []
        transactions = []
        for i, bid in bids_df.iterrows():
            if bid['buyer_id'] not in buyers and bid['place_id'] not in places_sold:
                buyers.append(bid['buyer_id'])
                places_sold.append(bid['place_id'])
                transactions.append(bid.to_dict())
        return transactions

    def execute_transactions(self, transactions):
        """Move the money and the places between buyers and sellers."""
        for t in transactions:
            buyer = self.hosts[int(t['buyer_id'])]
            seller = self.hosts[int(t['seller_id'])]
            place = self.places[int(t['place_id'])]

            # The buyer pays and the seller receives the money
            buyer.profits -= t['bid_price']
            seller.profits += t['bid_price']

            # The place changes owner
            seller.assets.remove(place.place_id)
            buyer.assets.add(place.place_id)
            place.host_id = buyer.host_id

            # Save the sale price at this step
            place.price[self.step] = t['bid_price']

    def clear_market(self):
        """Collect the bids of all hosts, approve them and execute them."""
        bids = []
        for host in self.hosts:
            bids = bids + host.make_bids()

        transactions = self.approve_bids(bids)
        if len(transactions) > 0:
            self.execute_transactions(transactions)
        return transactions

    def iterate(self):
        """One month: occupancy, profits and market."""
        self.step += 1
        for place in self.places:
            place.update_occupancy()
        for host in self.hosts:
            host.update_profits()
        return self.clear_market()
