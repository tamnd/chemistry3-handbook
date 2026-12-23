"""A2, Chapter 5, fig:ifr-ring-strain. The band of a cyclic ketone against the number of atoms in the ring, from a table."""

from _a2_05 import FULL, INFRARED, WIDTH, formula, math, page, ph, text

from chb.figlib import figure

H = 2.9
DATA = ((6, 1720), (5, 1750), (4, 1775))


@figure("a2-05-ring-strain", size=(FULL, H), kind="graph",
        alt="Three points that rise from left to right: a ring of six at 1720, a ring of five at 1750, a ring of four at 1775. At each point stands the formula of the ring with its C=O.")
def strain(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 3), (1700, 1800), box=(1.5, 1.2, WIDTH - 0.4, 6.6))
    f.axes("", "", xticks=(), yticks=(1700, 1725, 1750, 1775, 1800))
    text(c, 0.2, 7.05, "wavenumber in cm$^{-1}$", pos="right", gap=0, size="small")
    text(c, (1.5 + WIDTH - 0.4) / 2, 0.35, "atoms in the ring", size="small")
    for k, (n, v) in enumerate(DATA):
        p = f(k + 0.3, v)
        text(c, p[0], 1.2, str(n), pos="below", gap=4, size="small")
        c.circle(tuple(p), 0.1, n=30, color=INFRARED, fill=INFRARED)
        text(c, *p, str(v), pos="below", gap=6, color=INFRARED)
        unit = 0.72
        r = 1 / (2 * math.sin(math.pi / n))
        ring = [(r * math.sin(2 * math.pi * j / n), r * math.cos(2 * math.pi * j / n)) for j in range(n)]
        at = (p[0] + 1.6, p[1] - 0.45 if n < 6 else p[1] + 0.35)
        formula(c, at, ring, [(j, (j + 1) % n) for j in range(n)], unit=unit)
        formula(c, at, [ring[0], (0, r + 1, "O", 0.27)], [(0, 1, 2)], unit=unit, color=INFRARED, width=1.6)
