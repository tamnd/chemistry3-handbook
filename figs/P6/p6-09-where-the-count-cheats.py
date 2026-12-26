"""P6, Chapter 9, fig:lef-cheats. One set line gives always three ways, two set lines give one or two."""

from _p6_09 import FULL, GREY, MANY, SMALL, STORE, WAY, elements, page, rect, words
from chb.figlib import figure

COLOURS = "real"


def molecule(c, x, y, given, a=0.8):
    """The new molecule at (x, y) with its set lines: given has the directions, with True when the hydrogen atom is near."""
    for m, (dx, dy) in {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}.items():
        old = m in given
        c.segment((x, y), (x + a * dx, y + a * dy), color=STORE if old else GREY, width=1.6 if old else 0.9, dash="solid" if old else "dashed")
        if old:
            k = 0.45 if given[m] else 0.78
            c.circle((x + 1.18 * a * dx, y + 1.18 * a * dy), 0.14, color=STORE, fill=STORE, width=0.6)
            elements.atom(c, (x + k * a * dx, y + k * a * dy), "H", r=0.12, show="none")
    c.circle((x, y), 0.18, color=WAY, fill="white", width=1.8)


@figure("p6-09-where-the-count-cheats", size=(FULL, 2.55), kind="drawing",
        alt="Left, a row that grows: a new molecule with one set line. The hydrogen atom is near: 3 ways. It is far: 3 ways. Right, a ring "
            "that closes: a new molecule with two set lines. Both near: 1 way. One near and one far: 2 ways, twice. Both far: 1 way. The "
            "mean is one and a half.")
def f(c):
    page(c, FULL, 2.55)
    words(c, 2.5, 6.05, "a row that grows", color=STORE)
    words(c, 9.35, 6.05, "a ring that closes", color=STORE)
    c.segment((5.0, 0.2), (5.0, 6.3), color=GREY, width=0.5)
    for x, near, s in ((1.45, True, "near"), (3.7, False, "far")):
        molecule(c, x, 3.7, {"L": near})
        words(c, x, 5.2, s, size=SMALL)
        words(c, x, 2.1, "3 ways", color=MANY)
    words(c, 2.5, 0.9, "always 3: exact", color=MANY)
    for i, (u, v, n, s) in enumerate(((True, True, 1, "both near"), (True, False, 2, "one near"), (False, True, 2, "one near"),
                                      (False, False, 1, "both far"))):
        x = 6.5 + 2.0 * i
        molecule(c, x, 3.7, {"L": u, "U": v}, a=0.72)
        words(c, x, 5.2, s, size=SMALL)
        words(c, x, 2.1, f"{n} way" + "s" * (n > 1), color=MANY)
    rect(c, 5.3, 1.75, 13.3, 5.5, color=MANY, width=0.8)
    words(c, 9.35, 1.2, r"mean of the four: $\frac64 = \frac32$", color=MANY)
    words(c, 9.35, 0.55, "but in a ring they do not come equally often", size=SMALL, color=GREY)
