"""Shared by the two figures of the home lab of P2, Chapter 9: the mixture M, its cups, and simulated drops.

No person has made the cups yet. The ideal pH comes from the balance of the charges. The scatter is random numbers with
a fixed seed: each player sees the end colour at a pH that is off by about 0.06, and each has a dropper of his own.
"""

import random

from _p2_09 import CITRIC, KA, ph_of

CARBONIC = (10 ** -6.37, 10 ** -10.33)                 # as in Chapter 8
C = 2.5 / 192.12 / 0.050                               # the stocks in mol/L: 2.5 g of each powder in 50 mL of water
B = 2.5 / 84.01 / 0.050
VINEGAR = 0.83                                         # mol/L, 5 percent
TAP = 0.0015 * 50                                      # mmol of hydrogencarbonate in the 50 mL of a cup, tap water of 1.5 mmol/L
VOLUME = 55.0                                          # mL: 50 mL and 5 mL of juice
PORTIONS = (0, 3, 6, 12)                               # mL of M


def cup(sodium, citrate, vinegar=0.0, tap=TAP, volume=VOLUME):
    """The pH of a cup. sodium and citrate in mmol, vinegar in mL. The tap water keeps its carbon dioxide."""
    v = volume + vinegar
    return ph_of((sodium + tap) / v, [(citrate / v, CITRIC), (VINEGAR * vinegar / v, (KA,)), (1.13 * tap / v, CARBONIC)])


def soda_for(ph, acid=24.0, c=C):
    """The mL of soda stock that bring 24 mL of the acid stock to this pH, when all the gas has left."""
    lo, hi = 5.0, 60.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ph_of(mid * B / (acid + mid), [(acid * c / (acid + mid), CITRIC)]) < ph else (lo, mid)
    return lo


def end(portion, target, ph=6.3, c=C, tap=TAP, volume=VOLUME):
    """The mL of vinegar that bring a cup with this portion of M to the pH `target`."""
    soda = soda_for(ph, c=c)
    na, cit = portion * soda * B / (24 + soda), portion * 24 * c / (24 + soda)
    lo, hi = 0.0, 40.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cup(na, cit, mid, tap, volume) > target else (lo, mid)
    return lo


def reference(c=C, tap=TAP):
    """The pH of the cup R: 5 mL of acid stock and 4 mL of soda stock."""
    return cup(4 * B, 5 * c, tap=tap)


R = reference()
IDEAL = [end(p, R) for p in PORTIONS]
_rnd = random.Random(9)
PLAYERS = {"first": 20, "second": 24}                  # drops in 1 mL
DROPS = {who: [round(n * end(p, R + _rnd.gauss(0, 0.06))) for p in PORTIONS] for who, n in PLAYERS.items()}
if __name__ == "__main__":
    print("soda", soda_for(6.3), soda_for(6.0), soda_for(6.5), soda_for(6.3, c=C * 192.12 / 210.14), "R", R)
    print("ideal", IDEAL, DROPS)
    for w, n in PLAYERS.items():
        y = [d / n for d in DROPS[w]]
        mx, my = sum(PORTIONS) / 4, sum(y) / 4
        s = sum((x - mx) * (q - my) for x, q in zip(PORTIONS, y)) / sum((x - mx) ** 2 for x in PORTIONS)
        print(w, [round(q, 2) for q in y], "slope", s, my - s * mx, "less cup 0", [round((q - y[0]) / (y[1] - y[0]), 2) for q in y])
    print("start pH", [round(cup(p * soda_for(6.3) * B / (24 + soda_for(6.3)), p * 24 * C / (24 + soda_for(6.3))), 2) for p in PORTIONS])
    print("double water", [round(end(p, R, tap=2 * TAP, volume=110), 3) for p in PORTIONS], "same target")
    import itertools
    sl = [((end(12, reference(cc, t), ph, cc, t) - end(0, reference(cc, t), ph, cc, t)) / 12, end(0, reference(cc, t), ph, cc, t), ph, round(cc, 3), t) for ph, cc, t in itertools.product((6.0, 6.3, 6.5), (C, C * 192.12 / 210.14), (0.0, .075, .2))]
    print(min(sl), max(sl), max(q[1] for q in sl))
