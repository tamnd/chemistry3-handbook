"""P1, Chapter 13, fig:gas-air-on-a-mountain. The same mixture at the sea and at 5500 m, with half as many molecules."""

from _p1_13 import OXYGEN

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch
from chb.figlib import particles

SHARE, SEA, HIGH = 0.209476, 101.325, 50.5              # dry air, and kPa: U.S. Standard Atmosphere 1976, Tables 3 and I
assert (round(SHARE * SEA, 1), round(SHARE * HIGH, 1)) == (21.2, 10.6)
PLACES = (("at the sea", SEA, {"N2": 38, "O2": 10}, 5), ("5500 m high", HIGH, {"N2": 19, "O2": 5}, 11))
SIZE = 0.2


@figure("p1-13-air-on-a-mountain", size=(WIDE, 2.5), kind="particles",
        alt="Two boxes of one size. At the sea the box has 38 nitrogen and 10 oxygen molecules. At 5500 m it has 19 nitrogen and "
            "5 oxygen molecules. The pressure of the oxygen is 21.2 kPa at the sea and 10.6 kPa on the mountain.")
def mountain(c):
    k, w, h = SIZE / 0.5, 8.6, 6.4
    for i, (name, kpa, contents, seed) in enumerate(PLACES):
        x = 11.0 * i
        box = (x, 0, x + w, h)
        assert abs(contents["O2"] / sum(contents.values()) - SHARE) < 0.002
        names = [s for s, n in contents.items() for _ in range(n)]
        bodies = {s: [(k * particles.radius(e), k * a, k * b) for e, a, b in particles.shape(s)] for s in contents}
        ch.box(c, *box)
        for s, (a, b, turn) in zip(names, particles.scatter([bodies[s] for s in names], box, seed, 0.08), strict=True):
            ch.molecule(c, (a, b), s, r=SIZE, turn=turn, show="mark")
        c.text((x + w / 2, h + 0.7), name)
        c.text((x + w / 2, -0.8), f"all the air: {kpa:.1f} kPa")
        c.text((x + w / 2, -1.8), f"its oxygen: {SHARE * kpa:.1f} kPa", color=OXYGEN)
    ch.key(c, (0.2, -3.1), {"N2": 1, "O2": 1}, r=SIZE * 1.4, step=3.4)
    ch.not_to_scale(c, (11.0 + w / 2, -3.1))
