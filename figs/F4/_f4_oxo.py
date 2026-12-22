"""Two drawings of the same tetrahedral ion: for atoms that the Lewis drawing of the main groups does not cover."""

from _f4_tags import page

import math

REACH = 1.0


def oxo(c, x, y, middle, bonds, minus=(), bond=REACH):
    """An atom with four oxygens at the ends of a cross. bonds are the orders of the four bonds, from the right and
    against the clock, and minus are the numbers of the oxygens that carry a negative charge in the drawing."""
    c.label((x, y), rf"\mathrm{{{middle}}}", pos="center")
    wide = 0.36 if len(middle) > 1 else 0.24
    for k, order in enumerate(bonds):
        a = math.pi / 2 * k
        u, v = math.cos(a), math.sin(a)
        start, end = (wide if k % 2 == 0 else 0.26), bond - 0.24
        for s in ((0,) if order == 1 else (-0.06, 0.06)):
            c.segment((x + start * u - s * v, y + start * v + s * u), (x + end * u - s * v, y + end * v + s * u), width=1.2)
        c.label((x + bond * u, y + bond * v), r"\mathrm{O}", pos="center")
        if k in minus:
            c.label((x + bond * u + 0.24, y + bond * v + 0.2), "-", pos="center", size="footnotesize", tick=True)


def brackets(c, x, y, charge, r=1.35, arm=0.16):
    """Square brackets around an ion, with the charge of the whole at the upper right."""
    for s in (-1, 1):
        c.path([(x + s * (r - arm), y + r), (x + s * r, y + r), (x + s * r, y - r), (x + s * (r - arm), y - r)], width=1.0)
    c.label((x + r + 0.24, y + r - 0.08), charge, pos="center")


__all__ = ["brackets", "oxo", "page"]
