"""Shared by the figures of P1, Chapter 1: the colours, the masses, the densities, and the numbers of Jean Perrin.

ATOM has the mean mass of one atom in u (standard atomic weights), and DENSITY a density in g/cm3 near 20 degrees C
(PubChem). NA is the exact number of the SI since 2019. room(symbol) is the volume of a solid that belongs to one atom,
in cm3, and edge(symbol) the edge of a cube with that volume, in pm.

The numbers of Perrin come from Les Atomes (1913): COLUMN has the four heights in micrometres above the lowest plane he
used, 5 um over the floor, with his relative numbers of grains (page 147), and TRACK the middle one of the three tracks
on page 165, read by us from the printed grid. One square of the grid is 50/16 micrometres, and 30 s go by from one point
to the next.

coin_rows() is one simulated run of the lab with twenty coins, 20 rows of +1 and -1, and STOPS are the counts of coins after
which the lab writes down the place.
"""

import math
import random

from chb.figlib import tint

GRAIN = "#B45309"        # a grain that can be seen, orange
MARK = "#0F6868"         # a line or a word that is not a thing
COPPER, GOLD = "#B87333", "#C9971C"
FACE = {"C": tint("ink", 0.4), "H": "white", "O": tint("#C30503", 0.45)}     # a bar that stands for an element

ATOM = {"H": 1.008, "C": 12.011, "O": 15.999, "N": 14.007, "Al": 26.982, "Fe": 55.845, "Cu": 63.546, "Sn": 118.710,
        "Au": 196.967}
NA, KB = 6.02214076e23, 1.380649e-23
DENSITY = {"Al": 2.70, "Cu": 8.96, "Au": 19.3}


def room(symbol):
    return ATOM[symbol] / (DENSITY[symbol] * NA)


def edge(symbol):
    return room(symbol) ** (1 / 3) * 1e10


assert f"{room('Cu') * 1e23:.3f}" == "1.178" and round(edge("Cu")) == 228
assert round(edge("Al")) == 255 and round(edge("Au")) == 257

OXYGEN = {"CO": ATOM["O"] / ATOM["C"], "CO2": 2 * ATOM["O"] / ATOM["C"]}      # g of oxygen for 1 g of carbon
assert f"{OXYGEN['CO']:.3f}" == "1.332" and f"{OXYGEN['CO2']:.3f}" == "2.664"

COLUMN = ((0, 100), (30, 47), (60, 22.6), (90, 12))
SQUARE = 50 / 16                                                               # um
TRACK = [(6.1, 16.8), (10.3, 16.1), (10.7, 18.1), (9.2, 17.3), (7.7, 17.8), (10.9, 17.5), (10.2, 16.7), (8.7, 17.2),
         (8.9, 18.3), (10.3, 17.2), (9.5, 18.2), (7.5, 17.5), (9.5, 15.0), (9.0, 14.8), (8.9, 13.2), (8.7, 12.2),
         (9.1, 10.7), (9.9, 10.1), (12.2, 9.9), (12.1, 7.8), (12.9, 5.0), (12.2, 4.0), (12.1, 2.2), (10.4, 2.4),
         (10.7, 3.5), (10.8, 2.7), (11.8, 1.8), (11.6, 2.5), (10.3, 3.2), (10.1, 2.0), (11.4, 1.2), (14.4, 2.3)]


def mean_square(track, k):
    """The mean square of the distance between points that are k steps apart, in the square of the unit."""
    d = [math.dist(track[i], track[i + k]) ** 2 for i in range(len(track) - k)]
    return sum(d) / len(d)


STOPS = (4, 9, 16, 20)


def coin_rows(seed=1905, rounds=20):
    rnd = random.Random(seed)
    return [[rnd.choice((1, -1)) for _ in range(20)] for _ in range(rounds)]


def coin_squares(rows):
    """The mean square of the place after 4, 9, 16 and 20 coins."""
    return [sum(sum(r[:k]) ** 2 for r in rows) / len(rows) for k in STOPS]
