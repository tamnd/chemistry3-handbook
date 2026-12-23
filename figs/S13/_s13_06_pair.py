"""One atom beside the next one: the last electron of the second atom begins a new shell. For two figures of S13, Chapter 6."""

from _s13 import page, shells
from _s13_06 import PRICES, SHELLS, core, eV


def pair(c, height, first, second, first_ring, step, between):
    """Two atoms side by side with their counts and the price of the first electron."""
    page(c, 5.3, height)
    y = 2.54 * height / 2 + 0.55
    for x, s in ((3.2, first), (10.0, second)):
        n = SHELLS[s]
        shells(c, x, y, n, first=first_ring, step=step, r=0.14, start=0 if s == second else 90)
        core(c, x, y, sum(n), r=0.38)
        c.label((x, 1.55), rf"\mathrm{{{s}}}:\ \text{{{', '.join(map(str, n))}}}", pos="center")
        c.label((x, 0.95), rf"E_1 = {eV(PRICES[s][0])}\ \mathrm{{eV}}", pos="center")
    r = first_ring + (len(SHELLS[second]) - 1) * step
    c.text((10.0 + r + 0.14, y), "new", pos="right", gap=3)
    c.arrow((5.75, y), (6.95, y), color="ink", width=0.9)
    c.text((6.35, y), "+1 plus", pos="above", gap=3, size="footnotesize")
    c.text((6.73, 0.35), between)


__all__ = ["pair"]
