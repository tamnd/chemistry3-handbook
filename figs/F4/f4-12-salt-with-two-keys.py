"""F4, Chapter 12, fig:smi-rust. Iron(III) oxide drawn with bonds and as ions: two keys for one red powder."""

import random

from _f4_12 import MARK, MINUS, PLUS, graph, mono, page, tint

from chb import molecule as mole
from chb.figlib import FULL, figure

COLOURS = "real"
DRAWN = mole.read("O=[Fe]O[Fe]=O")
PLACES = ((0, 0), (1, 0), (1.8, 0.6), (2.6, 0), (3.6, 0))
KEYS = ("JEIPFZHSYJVQDO-UHFFFAOYSA-N", "LIKBJVNGSGBSGK-UHFFFAOYSA-N")
RED = "#9A3324"


@figure("f4-12-salt-with-two-keys", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="In the middle a dish with a red powder. Left, a drawing of two iron atoms and three oxygen atoms with bonds, and under it the key JEIPFZHSYJVQDO-UHFFFAOYSA-N. "
            "Right, a drawing of two iron ions and three oxide ions without bonds, and under it the key LIKBJVNGSGBSGK-UHFFFAOYSA-N.")
def two_keys(c):
    page(c, FULL, 2.6)
    graph(c, DRAWN, (2.4, 4.95), bond=0.95, r=0.3, at=PLACES)
    for x, y, words, col in ((9.55, 5.2, r"\mathrm{Fe}^{3+}", MINUS), (11.95, 5.2, r"\mathrm{Fe}^{3+}", MINUS), (8.6, 4.35, r"\mathrm{O}^{2-}", PLUS),
                             (10.75, 4.35, r"\mathrm{O}^{2-}", PLUS), (12.75, 4.35, r"\mathrm{O}^{2-}", PLUS)):
        c.circle((x, y), 0.4, fill=tint(col, 0.86), color=col, width=1.0)
        c.label((x, y), words, pos="center", tick=True)
    for x, words, key in ((2.4, "drawn with bonds", KEYS[0]), (10.75, "drawn as ions", KEYS[1])):
        c.text((x, 3.55), rf"\strut {words}", color="mutedtext")
        c.arrow((x, 3.2), (x, 2.7), color="muted", width=1.2)
        c.rounded_rect(x - 2.2, 1.35, x + 2.2, 2.55, 0.07, fill=tint(MARK, 0.86), color=MARK, width=1.0)
        c.text((x, 2.2), mono(key[:15]))
        c.text((x, 1.7), mono(key[15:]))
        c.text((x, 0.9), r"\strut key", color=MARK)
    rnd = random.Random(4)
    x, y = 6.58, 4.35
    c.path([(x - 1.05, y), (x - 0.5, y + 0.42), (x, y + 0.62), (x + 0.45, y + 0.44), (x + 1.05, y)], closed=True, fill=RED, color=RED, width=0.5)
    for _ in range(70):
        u, v = rnd.uniform(-0.95, 0.95), rnd.random()
        c.circle((x + u, y + 0.5 * v * (1 - abs(u))), 0.03, n=10, fill=tint(RED, rnd.uniform(0.15, 0.5)), color=None)
    c.path([(x - 1.35, y + 0.12), (x - 1.1, y - 0.3), (x + 1.1, y - 0.3), (x + 1.35, y + 0.12)], color="ink", width=1.3)
    c.segment((x - 1.35, y), (x + 1.35, y), color="ink", width=0.7)
    c.text((x, 3.55), r"\strut one powder", color=RED)
    c.label((x, 1.95), r"\neq", pos="center", size="large")
