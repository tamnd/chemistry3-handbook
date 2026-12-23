"""E1, Chapter 8, fig:lau-heaps. A box of washing powder and its fifteen heaps on a table, invented, sorted on paper."""

from _e1 import page
from _e1_08 import HEAPS, STRUT, heap

from chb.figlib import FULL, figure

# the size of a heap says large, middle or tiny, and not grams
SIZE = {"zeolite": 1.0, "washing|soda": 1.0, "anionic|surfactant": 0.85, "percar-|bonate": 0.85, "citrate": 0.7, "non-ionic|surfactant": 0.65,
        "soap": 0.6, "polycar-|boxylate": 0.55, "helper": 0.55}


@figure("e1-08-fifteen-heaps", size=(FULL, 2.95), kind="drawing",
        alt="An invented box of washing powder at the left, and fifteen small heaps in three rows beside it, each with its name: soap, two "
            "surfactants, washing soda, zeolite, citrate, polycarboxylate, four enzymes, percarbonate, a helper, brightener and perfume.")
def heaps(c):
    page(c, FULL, 2.95)
    c.rounded_rect(0.15, 1.6, 2.75, 6.1, 0.05, color="#6B7280", width=1.2, fill="#F1F2F4")
    c.path([(0.15, 6.1), (0.45, 6.75), (3.05, 6.75), (2.75, 6.1)], closed=True, color="#6B7280", width=1.2, fill="#E3E5E8")
    c.path([(2.75, 1.6), (3.05, 2.25), (3.05, 6.75)], color="#6B7280", width=1.2)
    for y, t in ((5.2, "washing"), (4.75, "powder"), (2.1, "example")):
        c.text((1.45, y), STRUT + t, color="mutedtext" if t == "example" else "ink")
    c.text((1.45, 1.0), STRUT + "one box")
    for k, (name, _) in enumerate(HEAPS):
        x, y = 4.35 + 2.05 * (k % 5), 5.55 - 2.35 * (k // 5)
        s = SIZE.get(name, 0.36)
        c.segment((x - 0.93, y), (x + 0.93, y), color="light", width=0.8)
        heap(c, x, y, 1.75 * s ** 0.5, 1.3 * s ** 0.8, seed=k + 3, dots=round(30 * s))
        for j, t in enumerate(name.split("|")):
            c.text((x, y - 0.27 - 0.4 * j), STRUT + t)
