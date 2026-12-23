"""A2, Chapter 6, fig:cnm-mirror. 1,4-Dimethylbenzene with its two mirrors that stand on the page, and a letter and a colour for each kind of carbon."""

from _a2 import page
from _a2_06 import carbon_kinds, disc, draw, mark, words

from chb.figlib import FULL, figure

H = 2.35
WORDS = (("the two CH$_3$", 2), ("the ring atoms that carry them", 2), ("the other ring atoms", 4))


@figure("a2-06-mirror-in-the-ring", size=(FULL, H), aspect="auto", kind="structure",
        alt="1,4-Dimethylbenzene lying on its side, with a dashed line along its length and a dashed line across. The two methyl groups have the letter a, the two ring atoms that carry them b, "
            "and the other four ring atoms c.")
def mirror(c):
    page(c, FULL, H)
    x, y = 3.2, 3.0
    d = draw(c, "1-4-xylene", x, y, 1.3, 30)
    kinds = carbon_kinds(d.mol)
    assert [len(k) for k in kinds] == [n for _, n in WORDS]
    c.segment((x - 3.15, y), (x + 3.15, y), color="muted", width=0.9, dash="dashed")
    c.segment((x, y - 2.4), (x, y + 2.4), color="muted", width=0.9, dash="dashed")
    words(c, x + 0.15, 5.6, "mirror", "mutedtext", pos="right", gap=0)
    words(c, 0.05, y - 0.5, "mirror", "mutedtext", pos="right", gap=0)
    mark(c, d, kinds, 0.22)
    for k, (w, n) in enumerate(WORDS):
        disc(c, 6.75, 4.1 - 0.75 * k, k, 0.22)
        words(c, 7.15, 4.1 - 0.75 * k, f"{w}: {n} atoms", pos="right", gap=0)
    words(c, 6.55, 1.6, "8 atoms, 3 kinds", pos="right", gap=0)
