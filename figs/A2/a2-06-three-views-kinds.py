"""A2, Chapter 6, fig:cnm-three-views. 4-Propan-2-ylbenzaldehyde as lines, as a molecule with its kinds and as a count. The shifts are the measured list of
data/A2/chemotion-cases."""

from _a2 import page
from _a2_06 import FILE2, carbon_kinds, draw, even, mark, words

from chb.figlib import FULL, figure

H = 2.4


@figure("a2-06-three-views-kinds", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three columns. What you see: seven lines at 192.1, 156.4, 134.7, 130.1, 127.3, 34.6 and 23.8 ppm. What the particles are: the molecule with a letter from a to g on its ten carbon atoms, three letters stand twice. "
            "What you write: four kinds of the ring, one CHO, one CH and one kind of CH3 make seven lines for ten atoms.")
def three_views(c):
    page(c, FULL, H)
    s = 13.46 / 3
    for k, head in enumerate(("What you see", "What the particles are", "What you write")):
        words(c, s * (k + 0.5), 5.7, rf"\textbf{{{head}}}")
        if k:
            c.segment((s * k, 0.2), (s * k, 5.4), color="light", width=0.8)
    even(c, (0.3, s - 0.4, 1.6, 4.7), FILE2, 1.0, axis="shift in ppm", ticks=(200, 100, 0), mark=False)
    d = draw(c, "4-propan-2-ylbenzaldehyde", 1.5 * s, 3.0, 0.68, 30 - 90 + 60)
    kinds = carbon_kinds(d.mol)
    assert len(kinds) == 7 and sorted(len(k) for k in kinds) == [1, 1, 1, 1, 2, 2, 2]
    mark(c, d, kinds, 0.18)
    x = 2 * s + 0.35
    for k, (name, n, m) in enumerate((("ring", 4, 6), ("CHO", 1, 1), ("CH", 1, 1), ("CH$_3$", 1, 2))):
        y = 4.2 - 0.52 * k
        words(c, x, y, name, pos="right", gap=0)
        words(c, x + 2.2, y, str(n), pos="left", gap=0)
        words(c, x + 3.6, y, str(m), pos="left", gap=0)
    words(c, x + 2.35, 4.8, "kinds", "mutedtext", pos="left", gap=0)
    words(c, x + 3.75, 4.8, "atoms", "mutedtext", pos="left", gap=0)
    c.segment((x, 2.3), (x + 3.75, 2.3), width=0.6)
    words(c, x + 2.2, 1.95, r"\textbf{7}", pos="left", gap=0)
    words(c, x + 3.6, 1.95, r"\textbf{10}", pos="left", gap=0)
    words(c, x, 1.1, "7 lines for 10 atoms", pos="right", gap=0)
