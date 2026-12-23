"""S15, Chapter 6, fig:lou-iron-gets-heavier. Iron wool takes oxygen from the air and becomes heavier rust."""

import math

from _s15 import MARK, page, pocket_scale
from _s15_03 import turn_of
from _s15_06 import M, mol

from chb.figlib import FULL, figure

RUST = 1.00 / M["Fe"] / 2 * M["Fe2O3"]
assert f"{RUST:.2f}" == "1.43" and f"{RUST - 1:.2f}" == "0.43"


def wool(c, x, y, colour):
    """A tangle of thin wire with the middle of its foot at (x, y)."""
    for a, b, q in ((3, 5, 0.3), (5, 4, 1.1), (4, 7, 2.0)):
        c.path([(x + 1.15 * math.sin(a * t / 40 + q) * (0.8 + 0.2 * math.cos(t / 9)), y + 0.62 + 0.55 * math.sin(b * t / 40)) for t in range(0, 252, 3)], color=colour, width=0.9)


@figure("s15-06-iron-gets-heavier", size=(FULL, 1.75), kind="drawing",
        alt="Left a scale with a tangle of iron wool, 1.00 g. Between, molecules of oxygen from the air with an arrow and the words 0.43 g of oxygen. Right a scale with the same tangle, now brown rust, 1.43 g.")
def f(c):
    page(c, FULL, 1.75)
    for x, words, name, colour in ((2.4, "1.00 g", "iron", "#6B7280"), (11.1, "1.43 g", r"rust, Fe$_2$O$_3$", "#9A3412")):
        y = pocket_scale(c, x, 0.75, words, 3.4)
        wool(c, x, y + 0.05, colour)
        c.text((x, 0.35), name)
    for k, (x, y) in enumerate(((5.2, 3.5), (6.2, 2.95), (7.2, 3.55), (8.2, 3.0), (4.6, 2.75))):
        mol(c, x, y, "O2", 0.2, turn_of(k))
    c.arrow((4.8, 1.95), (8.7, 1.95), color=MARK, width=1.4)
    c.text((6.75, 1.5), "0.43 g of oxygen", color=MARK)
    c.text((6.75, 1.05), "from the air", color="mutedtext")
