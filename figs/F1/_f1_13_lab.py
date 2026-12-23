"""Shared by the two figures of the home lab of F1, Chapter 13: six glasses of lemon juice with soda, their computed pH, and simulated readings.

No person has made the glasses yet. The readings are random numbers with a fixed seed around the computed row.
"""

import random

from _f1_13 import CITRIC, KW, OTHERS, POTASSIUM, charge, halve

STROKES = (0, 2, 4, 6, 8, 10)                          # mL of soda solution in each glass
JUICE, TOTAL = 10, 30                                  # mL of lemon juice, and mL in the glass in the end
SODA_WATER = 10 / 84.007 / 0.203                       # mol/L: 10 g in 200 g of water, taken as 203 mL
CARBONIC = 10 ** -6.35, 10 ** -10.33                   # P2, Chapter 8
STAYS = 0.010                                          # mol/L of CO2 that is still dissolved, between nothing and 0.034
GAPS = (3, 7, 11)                                      # the acid that does not exist, the same as in fig:num-no-steps
assert f"{SODA_WATER:.2f}" == "0.59"


def glass_ph(ml, acid=0.25, pk=CITRIC, stays=STAYS, other=1.0):
    """The pH of a glass with ml of soda solution, from the balance of its charges."""
    c = acid * JUICE / TOTAL
    plus = SODA_WATER * ml / TOTAL + other * (POTASSIUM + OTHERS) * JUICE / TOTAL
    gas = stays if ml else 0
    k1, k2 = CARBONIC

    def up(p):
        h = 10 ** -p
        return h + plus > c * charge(h, pk) + KW / h + k1 * gas / h + 2 * k1 * k2 * gas / h ** 2
    return halve(up, 0, 14, 60)[-1][2]


ROW = [glass_ph(ml) for ml in STROKES]
FAR = [glass_ph(ml, pk=GAPS) for ml in STROKES]
THIN = [glass_ph(ml, acid=0.20) for ml in STROKES]
THICK = [glass_ph(ml, acid=0.30) for ml in STROKES]
assert [f"{p:.1f}" for p in ROW] == ["2.3", "3.1", "3.8", "4.4", "5.0", "5.7"]
assert [f"{p:.1f}" for p in FAR] == ["2.4", "3.2", "5.7", "6.6", "7.0", "7.2"]
assert [f"{p:.1f}" for p in THIN] == ["2.4", "3.3", "4.2", "4.9", "5.7", "6.5"]
assert [f"{p:.1f}" for p in THICK] == ["2.3", "2.9", "3.5", "4.1", "4.6", "5.1"]

NOISE = 0.3
_rng = random.Random(13)
PAPER = [round(p + _rng.gauss(0, NOISE)) for p in ROW]  # read to a whole step


def jumps(row, n=20000, seed=5):
    """How often the largest rise between two neighbours is 0, 1, 2, 3 or more steps on the paper."""
    rng = random.Random(seed)
    out = [0, 0, 0, 0]
    for _ in range(n):
        r = [round(p + rng.gauss(0, NOISE)) for p in row]
        out[min(3, max(b - a for a, b in zip(r, r[1:])))] += 1
    return [k / n for k in out]


LEMON_JUMPS, FAR_JUMPS = jumps(ROW), jumps(FAR)
assert LEMON_JUMPS[3] < 0.002 and round(FAR_JUMPS[3], 2) == 0.65, (LEMON_JUMPS, FAR_JUMPS)


def acid_in_lemon(ml, reading):
    """The other way round: the citric acid of the undiluted juice, in mol/L, from the pH of one glass."""
    h = 10 ** -reading
    plus = h + SODA_WATER * ml / TOTAL + (POTASSIUM + OTHERS) * JUICE / TOTAL
    return plus / charge(h) * TOTAL / JUICE
