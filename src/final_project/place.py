"""Place class: one listing (one cell) of the city grid."""
import random


class Place:
    """A listing with an owner, neighbours, area, nightly rate and prices."""

    def __init__(self, place_id, host_id, city):
        self.place_id = place_id   # unique id, also its position on the grid
        self.host_id = host_id     # id of the current owner
        self.city = city           # the city this place belongs to

    def setup(self):
        """Add neighbours, area, rate and price to the place."""
        n = self.city.size
        x = self.place_id % n      # column
        y = self.place_id // n     # row

        # The 8 cells around the place (fewer if it is on the border)
        neighbours = [(x-1, y-1), (x, y-1), (x+1, y-1),
                      (x-1, y),             (x+1, y),
                      (x-1, y+1), (x, y+1), (x+1, y+1)]
        neighbours = [i + j*n for i, j in neighbours
                      if 0 <= i < n and 0 <= j < n]
        self.neighbours = neighbours

        # Area: 0 = bottom-left, 1 = bottom-right, 2 = top-left, 3 = top-right
        self.area = (x >= n/2) + 2 * (y >= n/2)

        # Nightly rate: random number in the range of its area
        low, high = self.city.area_rates[self.area]
        self.rate = random.randint(low, high)

        # Sale prices {step: price}. At the start: 900 nights of rent
        self.price = {0: 900 * self.rate}

    def update_occupancy(self):
        """Choose how many nights the place is booked this month."""
        # Mean rate of all the places in the same area
        rates = [place.rate for place in self.city.places
                 if place.area == self.area]
        mean_rate = sum(rates) / len(rates)

        # More expensive than the area mean -> fewer nights booked
        if self.rate > mean_rate:
            self.occupancy = random.randint(5, 15)
        else:
            self.occupancy = random.randint(10, 20)
