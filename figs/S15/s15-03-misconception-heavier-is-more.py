"""S15, Chapter 3, fig:tbl-misconception-heavier-is-more. Equal masses of sugar and water, and one molecule of sugar against 19 of water."""

from _s15 import page
from _s15_03 import TEN, turn_of, weigh

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

assert round(TEN["sugar"][0] / TEN["water"][0]) == 19


@figure("s15-03-misconception-heavier-is-more", size=(FULL, 2.3), kind="particles",
        alt="Two scales that both show 10 g. Over the left one, sugar, stands one large block, one molecule of C12H22O11. Over the right one, water, stand 19 small molecules of H2O.")
def f(c):
    page(c, FULL, 2.3)
    weigh(c, 3.3, 0.7, "10 g", "sugar", w=3.0)
    weigh(c, 10.0, 0.7, "10 g", "water", w=3.0)
    c.rounded_rect(1.7, 2.1, 4.9, 4.4, 0.1, width=1.0, fill=tint("#B45309", 0.8))
    c.label((3.3, 3.25), r"\mathrm{C_{12}H_{22}O_{11}}", pos="center")
    c.text((3.3, 4.85), "1 molecule")
    k = 0
    for row, many in enumerate((6, 7, 6)):
        for i in range(many):
            ch.molecule(c, (10.0 + 0.75 * (i - (many - 1) / 2), 2.45 + 0.8 * row), "H2O", r=0.24, turn=turn_of(k))
            k += 1
    assert k == 19
    c.text((10.0, 4.85), "19 molecules")
    c.text((6.2, 3.25), "against", color="mutedtext")
