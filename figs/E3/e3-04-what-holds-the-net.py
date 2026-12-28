"""E3, Chapter 4, fig:egg-what-holds. Oily side chains together, a bridge of sulfur, a calcium ion between two charges."""

from _e3 import drop
from _e3_04 import FAT, FULL, GREY, INK, PROTEIN, card, figure, page, wave, words


def two(c, x):
    """Two pieces of chain, one above the other. It gives back the heights of the lines at the place x + u."""
    up = wave((x + 0.15, 4.75), (x + 3.95, 4.75), 0.09, 2, 0.4)
    low = wave((x + 0.15, 1.75), (x + 3.95, 1.75), 0.09, 2, 2.2)
    for line in (up, low):
        c.path(line, color=PROTEIN, width=2.6)

    def at(line, u):
        return min(line, key=lambda p: abs(p[0] - x - u))
    return (lambda u: at(up, u)), (lambda u: at(low, u))


@figure("e3-04-what-holds-the-net", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="Three panels, each with two red pieces of chain. Left, zigzag oily side chains of both chains lie together and drops of "
            "water stand outside. Middle, a side group of each chain ends in S and the two S are joined by a bond. Right, a "
            "calcium ion with two plus charges lies between two groups with a minus charge.")
def holds(c):
    page(c, FULL, 2.7)
    for k, name in enumerate(("oily side chains", "a bridge of sulfur", "a calcium ion")):
        x = 0.15 + 4.5 * k
        card(c, x, 0.2, x + 4.1, 5.95, color=GREY)
        words(c, x + 2.05, 6.4, name)
        up, low = two(c, x)
        if k == 0:
            for u, line, s in ((0.9, up, -1), (1.7, up, -1), (2.5, up, -1), (3.3, up, -1), (1.3, low, 1), (2.1, low, 1), (2.9, low, 1)):
                a, b = line(u)
                c.path([(a, b)] + [(a + (0.12 if j % 2 else -0.12), b + s * (0.25 + 0.27 * j)) for j in range(7)], color=FAT, width=2.0)
            for u, y in ((0.6, 5.25), (1.6, 5.3), (2.6, 5.25), (3.5, 5.3), (0.5, 0.85), (1.5, 0.75), (2.5, 0.85), (3.4, 0.75)):
                drop(c, x + u, y, 0.14)
        if k == 1:
            (a, b), (d, e) = up(2.05), low(2.05)
            for p, q in (((a, b), (a, 3.93)), ((d, e), (d, 2.57)), ((a, 3.45), (d, 3.05))):
                c.segment(p, q, color=INK, width=1.8)
            for v in (3.69, 2.81):
                c.circle((a, v), 0.27, color="#854D0E", fill="#FACC15", width=1.1)
                c.text((a, v), "S")
            words(c, a + 0.28, 3.25, "covalent", pos="right")
        if k == 2:
            for (a, b), v, w in ((up(2.05), 4.1, 1), (low(2.05), 2.4, -1)):
                c.segment((a, b), (a, v + 0.25 * w), color=INK, width=1.8)
                c.circle((a, v), 0.26, color=INK, fill="#E5E7EB", width=1.1)
                c.text((a, v), "$-$")
            c.circle((x + 2.05, 3.25), 0.5, color="#0F6868", fill="#CDE7E5", width=1.2)
            c.text((x + 2.05, 3.25), "$\\text{Ca}^{2+}$")
