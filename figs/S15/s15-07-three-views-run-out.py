"""S15, Chapter 7, fig:run-three-views-run-out. A quiet cup in the three views, after all of the acid has reacted."""

from _s15 import MARK, open_cup
from _s15_06 import SHAPES

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("s15-07-three-views-run-out", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="A quiet cup in three views. What you see: an open cup with a clear liquid and no bubbles. What the particles do: three sodium ions with the sign plus, two acetate ions and one hydrogencarbonate ion with the sign minus, "
            "and no acetic acid. What the symbols say: acid 0 mol, HCO3 minus left over.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    open_cup(see, 5.0, 2.6, w=8.0, h=4.4, level=0.5)
    see.text((5.0, 7.9), "no bubbles", pos="center")
    see.text((5.0, 1.3), "it is quiet", pos="center")
    for x, y, s in ((1.5, 7.6, "Na+"), (8.4, 5.2, "Na+"), (1.5, 1.6, "Na+"), (5.2, 7.5, "CH3COO-"), (6.2, 1.7, "CH3COO-")):
        ch.molecule(do, (x, y), s, r=0.82 if s == "Na+" else 0.6, show="symbol" if s == "Na+" else "mark", shapes=SHAPES)
    ch.molecule(do, (3.9, 4.7), "HCO3-", r=0.6, shapes=SHAPES)
    do.rounded_rect(1.75, 3.2, 5.9, 6.1, 0.3, color=MARK, width=1.1)
    for x, y in ((5.35, 5.6), (7.5, 7.5), (8.5, 1.7)):
        do.label((x, y), "-", pos="center", size="large")
    symbols.text((5.0, 7.7), "acid:", pos="center")
    symbols.text((5.0, 6.6), "0 mol", pos="center")
    symbols.label((5.0, 4.7), r"\mathrm{HCO_3^-}:", pos="center")
    symbols.text((5.0, 3.6), "left over", pos="center")
    symbols.text((5.0, 1.6), "the acid ran out", pos="center", color=MARK)
