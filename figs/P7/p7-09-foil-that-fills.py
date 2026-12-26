"""P7, Chapter 9, fig:way-foil-that-fills. A foil of palladium that loses hydrogen, in three views."""

import math

from _p7 import METAL, STRUT, page, tint
from _p7_09 import MARK, RUST, water

from chb.figlib import FULL, figure


def atom(c, x, y):
    """Hydrogen in a gap of the metal: a small ring."""
    c.circle((x, y), 0.085, color=RUST, width=1.1, fill="white", layer=MARK)


@figure("p7-09-foil-that-fills", size=(FULL, 3.0), kind="drawing",
        alt="Three pictures side by side. The first: a round window with a sheet of metal behind it, and liquid in front. The second: rows of large grey discs, the palladium atoms, with small rings in the gaps "
            "between them, the hydrogen. The liquid is at the left. Near this face there are few rings, inside many. The third: the amount of hydrogen starts at zero at the face, rises and "
            "becomes flat inside.")
def foil(c):
    page(c, FULL, 3.0)
    low, high = 1.6, 6.4
    c.rounded_rect(0.5, 2.0, 3.7, 6.0, 0.15, color="ink", width=1.0, fill=tint(METAL, 0.9))
    c.circle((2.1, 4.0), 1.1, color="ink", width=1.0, fill=tint(METAL, 0.35))
    c.text((2.1, 5.5), STRUT + "holder")
    c.text((2.1, 4.0), STRUT + "foil")
    x0, x1 = 4.7, 8.9
    face, a = 5.55, 0.62
    water(c, x0, low, face, high)
    gaps = []
    for i in range(6):
        for k in range(8):
            x, y = face + 0.3 + a * i, low + 0.25 + a * k
            if x < x1 + 0.05 and y < high:
                c.circle((x, y), 0.23, color=METAL, width=0.7, fill=tint(METAL, 0.6))
                if k < 7 and i < 5:
                    gaps.append((i, x + a / 2, y + a / 2))
    empty = {0: (0, 1, 2, 4, 5, 6), 1: (1, 2, 4, 6), 2: (0, 3, 5), 3: (4,), 4: ()}
    for n, (i, x, y) in enumerate(gaps):
        if n % 7 not in empty[i] and y < high - 0.1:
            atom(c, x, y)
    c.arrow((x0 + 1.9, low - 0.35), (x0 + 0.35, low - 0.35), color=RUST, width=1.3)
    c.text((x0 + 0.42, high), STRUT + "liquid", pos="above", gap=1)
    c.text((x0 + 2.55, high), STRUT + "palladium", pos="above", gap=1)
    u0, u1 = 10.1, 13.1
    c.path([(u0, low), (u1, low), (u1, high), (u0, high)], closed=True, color=None, fill=tint(METAL, 0.85))
    water(c, u0 - 0.6, low, u0, high)
    c.segment((u0, low), (u0, high), width=0.9)
    c.segment((u0 - 0.6, low), (u1, low), width=0.9)
    c.path([(u0 + 3.0 * k / 60, low + 3.7 * math.erf(2.1 * k / 60)) for k in range(61)], color=RUST, width=2.4)
    c.text((u0 + 1.4, high), STRUT + "amount of H", pos="above", gap=1)
    for x, words in ((2.1, "(a) what you see"), ((x0 + x1) / 2, "(b) what the particles do"), (11.4, "(c) what the symbols say")):
        c.text((x, 0.5), STRUT + words)
