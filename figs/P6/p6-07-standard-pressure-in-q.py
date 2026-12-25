"""P6, Chapter 7, fig:keq-standard-pressure. The open states for each molecule of six gases, part by part."""

from _p6_07 import FACTOR, FULL, MANY, MASS, ROOM, SMALL, STORE, TEX, WAY, WEIGHT, flying, log10, page, power, rect, rot, vib, words

from chb.figlib import figure

NAMES = ("H2", "HD", "D2", "HI", "I2", "I")


def parts(n):
    """Flying, turning, shaking, electrons."""
    if n == "I":
        return flying(MASS["I"], ROOM), 1, 1, 4
    return flying(WEIGHT[n], ROOM), rot(n, ROOM), vib(n, ROOM), 1


def product(n):
    a, b, s, e = parts(n)
    return a * b * s * e


assert [f"{product(n):.2e}" for n in ("H2", "HI", "I2", "I")] == ["2.19e+05", "1.88e+09", "6.96e+11", "2.28e+08"], [product(n) for n in NAMES]


@figure("p6-07-standard-pressure-in-q", size=(FULL, 2.9), kind="graph",
        alt="Six bars on a line of powers of ten from 1 to ten to the 12. Flying gives most of each bar. H2 ends at 2.2 times ten to the 5, HD "
            "at 1.0 and D2 at 1.2 times ten to the 6, HI at 1.9 times ten to the 9, I2 at 7.0 times ten to the 11, and iodine atoms at "
            "2.3 times ten to the 8.")
def f(c):
    page(c, FULL, 2.9)
    x0, x1, y0 = 1.5, 11.3, 1.25
    for p in range(0, 13, 2):
        x = x0 + (x1 - x0) * p / 12
        c.segment((x, y0 - 0.08), (x, y0), width=0.9)
        words(c, x, y0 - 0.32, "1" if not p else f"$10^{{{p}}}$", size=SMALL)
    c.segment((x0, y0), (x1, y0), width=0.9)
    for i, n in enumerate(NAMES):
        y, x = 5.95 - 0.87 * i, x0
        for v, color, k in zip(parts(n), (WAY, MANY, FACTOR, STORE), (0.55, 0.4, 0.3, 0.4)):
            w = (x1 - x0) * log10(v) / 12
            if w > 0.02:
                rect(c, x, y - 0.26, x + w, y + 0.26, color=color, fill=color, k=k, width=0.7)
                x += w
        words(c, x0 - 0.2, y, TEX.get(n, "I"), pos="left")
        words(c, x + 0.15, y, power(product(n), 1), pos="right", size=SMALL)
    words(c, 6.4, 0.42, "open states for each molecule at 25 °C and 1 bar", size=SMALL)
    keys = ((2.0, "flying", WAY, 0.55), (4.1, "turning", MANY, 0.4), (6.4, "shaking", FACTOR, 0.3), (8.75, "electrons of the atom", STORE, 0.4))
    for x, s, color, k in keys:
        rect(c, x, 6.85, x + 0.3, 7.1, color=color, fill=color, k=k, width=0.7)
        words(c, x + 0.42, 6.97, s, pos="right", size=SMALL)
