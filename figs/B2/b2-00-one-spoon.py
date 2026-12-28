"""B2, Preface, fig:b2-one-spoon. Five grams of glucose and the four books: what goes in, what comes out, and what is kept."""

import math

from _b2 import BOOKS, STRUT, note, page, sign, tint
from _b2_00 import BLUE, W
from chb.figlib import FULL, figure

SIZE = (FULL, 2.35)
ROWS = [("carbon", r"$1.0 \times 10^{23}$ atoms", r"the same atoms, in 7.3 g of $\mathrm{CO_2}$"),
        ("electrons", r"$4.0 \times 10^{23}$ electrons", "all on oxygen, in 3.0 g of water"),
        ("protons", r"about 3 mol of $\mathrm{H^+}$ go out", "and come back through a wheel"),
        ("Gibbs energy", "80 kJ", "42 kJ in 0.83 mol of ATP, and heat")]


@figure("b2-00-one-spoon", size=SIZE, aspect="auto", kind="story",
        alt="A spoon with 5.0 grams of glucose, and 5.3 grams of oxygen beside it. Four lines follow. Carbon: one times ten to the 23 atoms go in, the same atoms come out in 7.3 grams of carbon dioxide. Electrons: four times ten to the 23 go in, all end on oxygen in 3.0 grams of water. "
            "Protons: about three moles go out through a wall and come back through a wheel. Gibbs energy: 80 kilojoules, of which 42 are held for a while in 0.83 moles of ATP, and the rest is heat.")
def f(c):
    page(c, *SIZE)
    y = 5.2
    bowl = [(1.15 + 0.75 * math.cos(math.radians(a)), y - 0.42 * math.sin(math.radians(a))) for a in range(0, 181, 6)]
    heap = [(1.15 + 0.7 * math.cos(math.radians(a)), y + 0.3 * math.sin(math.radians(a))) for a in range(0, 181, 6)]
    c.path([(1.88, y), (2.4, y + 0.02), (3.4, y + 0.14), (4.6, y + 0.36)], color="#6B7280", width=3.6)
    c.polygon(heap, fill="white", color="#6B7280", width=1.0)
    c.polygon(bowl, fill="#D5D9DE", color="#6B7280", width=1.2)
    c.text((5.0, y + 0.1), STRUT + r"5.0 g of glucose, and 5.3 g of oxygen that nobody weighs", pos="right", gap=0)
    for x, t in ((0.15, "the book"), (3.15, "goes in"), (7.35, "comes out")):
        c.text((x, 4.05), STRUT + t, pos="right", size="small", color="mutedtext", gap=0)
    for k, (book, a, b) in enumerate(ROWS):
        v = 3.4 - 0.72 * k
        if k % 2 == 0:
            c.polygon([(0.05, v - 0.36), (W, v - 0.36), (W, v + 0.36), (0.05, v + 0.36)], fill=tint(BLUE, 0.93), color=None)
        sign(c, book, 0.4, v, r=0.15)
        c.text((0.75, v), STRUT + book, pos="right", color=BOOKS[book], gap=0)
        c.text((3.15, v), STRUT + a, pos="right", gap=0)
        c.text((7.35, v), STRUT + b, pos="right", gap=0)
    note(c, W, 0.4, words="computed, with about 30 ATP for one glucose")
