"""S15, Chapter 6, fig:lou-where-did-it-go. The gas fills the open cup and runs over its rim."""

from _s15 import MARK, open_cup, page
from _s15_03 import turn_of
from _s15_06 import mol

from chb.figlib import FULL, figure

IN = [(5.1, 1.75), (6.0, 1.6), (6.9, 1.75), (7.8, 1.62), (8.5, 1.95), (5.5, 2.35), (6.45, 2.3), (7.35, 2.4), (8.2, 2.6), (4.9, 2.75), (5.8, 3.0), (6.8, 2.98)]
OUT = [(3.95, 3.45), (3.3, 2.9), (2.95, 2.1), (2.5, 1.2), (9.5, 3.45), (10.15, 2.9), (10.5, 2.1), (10.95, 1.2), (6.3, 3.75), (7.6, 3.6), (1.4, 0.6), (12.1, 0.6)]


@figure("s15-06-where-did-it-go", size=(FULL, 1.85), kind="particles",
        alt="An open cup. Molecules of carbon dioxide lie over the liquid up to the rim, and others run over the rim on both sides and down to the table.")
def f(c):
    page(c, FULL, 1.85)
    c.segment((0.3, 0.3), (13.2, 0.3), color="muted", width=0.8)
    open_cup(c, 6.75, 0.32, 5.6, 2.9, 0.33)
    for k, (x, y) in enumerate(IN + OUT):
        mol(c, x, y, "CO2", 0.15, turn_of(k))
    for s in (-1, 1):
        q = [(6.75 + s * u, v) for u, v in ((2.75, 4.0), (3.7, 3.75), (4.25, 2.7), (4.75, 1.55))]
        c.path(q, color=MARK, width=1.2, arrow="->")
    c.text((1.5, 3.9), "over the rim", color=MARK)
    c.text((12.0, 3.9), "over the rim", color=MARK)
    c.text((6.75, 0.8), "liquid", color="mutedtext")
