"""P2, Chapter 2, fig:sol-spectators. The same mixture, with the ions that stay in the water drawn pale."""

import importlib

from _p2_02 import CLEAR, MARK, SOLID, tint, view_box

from chb.figlib import BACK, FULL, figure
from chb.figlib import chem as ch

pairs = importlib.import_module("p2-02-ion-pairs")
NET = ch.equation({"Mg^2+": 1, "CO3^2-": 1}, {"MgCO3": 1}, {"Mg^2+": "aq", "CO3^2-": "aq", "MgCO3": "s"})


@figure("p2-02-spectators", size=(FULL, 2.3), kind="particles",
        alt="The box of the mixture again, with the eight sodium and the four sulfate ions drawn pale and the block of "
            "magnesium carbonate in full colour. Beside it stand all six terms of the ionic equation with sodium and "
            "sulfate struck out on both sides, and below it the net equation: magnesium ion plus carbonate ion gives "
            "solid magnesium carbonate.")
def spectators(c):
    c.path([(0, 0), (9.4, 0), (9.4, 8.4), (0, 8.4)], color=None, closed=True, layer=BACK, fill=CLEAR)
    view_box(c, 0, 0, 9.4, 8.4)
    pairs.spread(c, ("Na+", "SO4^2-"), 0.1, 2.4, 9.3, 8.3, 3, pale=True)
    pairs.block(c, 3.2, 0.68)
    x = 10.6
    c.text((x, 7.9), "all that is in the water", pos="right", gap=0)
    for y, terms in ((6.6, (("Mg^2+", 0), ("SO4^2-", 1), ("2Na+", 1), ("CO3^2-", 0))),
                     (5.0, (("MgCO3", 2), ("SO4^2-", 1), ("2Na+", 1)))):
        at = x + 1.0 + (0 if y > 6 else 1.6)
        for k, (t, out) in enumerate(terms):
            c.label((at, y), ch.tex(t) if t[0] != "2" else "2\\," + ch.tex(t[1:]), pos="center", color="muted" if out == 1 else "ink")
            if out == 1:
                c.segment((at - 1.05, y - 0.32), (at + 1.05, y + 0.32), color=MARK, width=0.7)
            if k < len(terms) - 1:
                c.label((at + 1.6, y), "+", pos="center")
            at += 3.2
    c.label((x + 0.9, 5.0), "\\longrightarrow", pos="center")
    c.text((x, 3.2), "what happens", pos="right", gap=0)
    c.rounded_rect(x, 0.9, x + 12.2, 2.6, 0.3, color=SOLID, width=0.6, fill=tint(SOLID, 0.9))
    c.label((x + 6.1, 1.75), NET, pos="center")
