"""S13, Chapter 11, fig:fam-melting-down-the-group. Melting point, radius and density of the five metals."""

from _s13_11 import ALKALI, SOFT, card

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = ((r"\text{melts at}", r"\mathrm{^\circ C}", [card(s).melting for s in ALKALI], (0, 200), range(0, 201, 50), 0),
        (r"\text{radius}", r"\mathrm{pm}", [card(s).radius for s in ALKALI], (100, 260), range(100, 251, 50), 0),
        (r"\text{density}", r"\mathrm{g/cm^3}", [card(s).density for s in ALKALI], (0, 2.0), (0, 0.5, 1, 1.5, 2), 2))
assert ROWS[2][2][2] < ROWS[2][2][1]


@figure("s13-11-melting-down-the-group", size=(FULL, 2.6), panels=3, kind="graph",
        alt="Three graphs for lithium, sodium, potassium, rubidium and caesium. The melting point falls from 180 to 98, 64, 39 and 29 degrees Celsius, in steps that get smaller. The radius grows from "
            "128 to 244 picometres. The density grows from 0.53 to 1.91 grams per cubic centimetre, but potassium with 0.86 is less dense than sodium with 0.97.")
def down(*panels):
    for c, (name, unit, values, yr, ticks, digits) in zip(panels, ROWS, strict=True):
        c.view(0, 4.4, 0, 6.2)
        f = ph.Frame(c, (0.5, 5.5), yr, box=(0.9, 0.7, 4.1, 5.0))
        f.axes("", name, "", unit, xticks=range(1, 6), xticklabels=[rf"\mathrm{{{s}}}" for s in ALKALI], yticks=ticks)
        f.curve((range(1, 6), values), color=SOFT, width=0.8, dash="dotted")
        for k, v in enumerate(values, 1):
            odd = digits and k == 3
            c.point(f(k, v), color="#B91C1C" if odd else SOFT, r=2.8)
