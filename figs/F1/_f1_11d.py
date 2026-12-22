"""Shared by the figures of F1, Chapter 11, Section 11.4: packets of energy on places, and the ladders of two molecules.

The vibrations are those of Huber and Herzberg (huberherzberg2026), the constants those of codata2022.
"""

import math
from itertools import product

KB, H, NA, LIGHTSPEED = 1.380649e-23, 6.62607015e-34, 6.02214076e23, 2.99792458e10     # J/K, J s, 1/mol, cm/s
R = KB * NA
ROOM = 298.15


def shares(places, packets):
    """The number of ways to put equal packets on numbered places: dots and bars in one row."""
    return math.comb(packets + places - 1, packets)


def one_place(places, packets, top):
    """The chance that a given place has 0, 1, ... top packets, when all ways count the same."""
    return [shares(places - 1, packets - j) / shares(places, packets) for j in range(top + 1)]


ALL5 = [w for w in product(range(6), repeat=5) if sum(w) == 5]          # every way of five packets on five places
assert len(ALL5) == shares(5, 5) == 126
KINDS5 = {}
for _w in ALL5:
    KINDS5.setdefault(tuple(sorted(_w, reverse=True)), []).append(_w)
assert {k: len(v) for k, v in KINDS5.items()} == {(5, 0, 0, 0, 0): 5, (4, 1, 0, 0, 0): 20, (3, 2, 0, 0, 0): 20, (3, 1, 1, 0, 0): 30,
                                                  (2, 2, 1, 0, 0): 30, (2, 1, 1, 1, 0): 20, (1, 1, 1, 1, 1): 1}
FIVE = [sum(w[0] == j for w in ALL5) for j in range(6)]
assert FIVE == [56, 35, 20, 10, 4, 1] and all(math.isclose(a / 126, b) for a, b in zip(FIVE, one_place(5, 5, 5), strict=True))

HUNDRED = one_place(100, 100, 12)
assert [f"{x:.3f}" for x in HUNDRED[:4]] == ["0.497", "0.251", "0.126", "0.063"] and f"{shares(100, 100):.1e}" == "4.5e+58"
assert all(0.47 < b / a < 0.51 for a, b in zip(HUNDRED, HUNDRED[1:], strict=False))


def pass_on(rng, places, steps):
    """`places` is a list of packets. At each step two places are drawn, and the first gives a packet to the second, if it has one."""
    n = len(places)
    for _ in range(steps):
        a, b = rng.randrange(n), rng.randrange(n - 1)
        b += b >= a
        if places[a]:
            places[a] -= 1
            places[b] += 1
    return places


def rung(we, wx, j=1):
    """The energy of step j above the lowest one, in J, from the two constants of the vibration in 1/cm."""
    return (we * j - wx * j * (j + 1)) * H * LIGHTSPEED


IODINE, NITROGEN = rung(214.502, 0.6147), rung(2358.57, 14.324)
assert f"{IODINE * NA / 1000:.2f} {NITROGEN * NA / 1000:.1f} {R * ROOM / 1000:.2f}" == "2.55 27.9 2.48"
assert f"{rung(214.502, 0.6147, 5) * NA / 1000:.1f} {5 * IODINE * NA / 1000:.1f}" == "12.6 12.8"       # the steps are nearly equal


def ladder(step, temperature, top):
    """The shares of the rungs 0 to top of a ladder with equal steps."""
    x = math.exp(-step / (KB * temperature))
    return [(1 - x) * x ** j for j in range(top + 1)]


assert [f"{100 * p:.1f}" for p in ladder(IODINE, ROOM, 4)] == ["64.3", "23.0", "8.2", "2.9", "1.0"]
assert [f"{100 * p:.0f}" for p in ladder(IODINE, 600, 5)] == ["40", "24", "14", "9", "5", "3"]
assert f"{math.exp(-IODINE / (KB * ROOM)):.3f} {1e6 * math.exp(-NITROGEN / (KB * ROOM)):.0f}" == "0.357 13"
assert round(IODINE / (KB * math.log(2))) == 443                        # one packet for each molecule

PROTON = H * 42.577478461e6 * 9.4                                       # the two levels of a proton in a magnet of 9.4 T
assert f"{PROTON:.3g} {1e6 * math.tanh(PROTON / (2 * KB * ROOM)):.0f} {PROTON / H / 1e6:.0f}" == "2.65e-25 32 400"
