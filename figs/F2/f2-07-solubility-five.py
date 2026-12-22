"""F2, Chapter 7, fig:cry-solubility-five. The solubility of five solids in water, from Seidell 1919."""

from _f2_07_curves import BENZOIC, BENZOIC_COLOUR, EPSOM, EPSOM_COLOUR, SALICYLIC, SALICYLIC_COLOUR, SALT, SALT_COLOUR, SUGAR, SUGAR_COLOUR

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f2-07-solubility-five", size=(FULL, 3.0), kind="graph",
        alt="Two graphs of solubility in grams for 100 grams of water against temperature from 0 to 100 degrees. Left: sugar climbs from 179 to 487. Right, on a scale to 80: Epsom salt climbs from 27 "
            "to 68, table salt stays between 36 and 39, and salicylic acid and benzoic acid lie near zero until 60 degrees and reach 8 and 6 at 100 degrees.")
def five(c):
    c.view(-0.9, 15.6, -1.3, 8.0)
    left = ph.Frame(c, (0, 100), (0, 500), box=(0, 0, 5.4, 6.8))
    right = ph.Frame(c, (0, 100), (0, 80), box=(7.7, 0, 13.1, 6.8))
    left.axes("", "", xticks=range(0, 101, 20), yticks=range(0, 501, 100), over=(0.3, 0.3))
    right.axes("", "", xticks=range(0, 101, 20), yticks=range(0, 81, 20), over=(0.3, 0.3))
    for f, rows, colour, dots in ((left, SUGAR, SUGAR_COLOUR, 1), (right, EPSOM, EPSOM_COLOUR, 1), (right, SALT, SALT_COLOUR, 1), (right, SALICYLIC, SALICYLIC_COLOUR, 0), (right, BENZOIC, BENZOIC_COLOUR, 0)):
        f.curve(([t for t, _ in rows], [g for _, g in rows]), color=colour)
        if dots:
            for t, g in rows:
                c.circle(f(t, g), 0.07, fill=colour, color=None)
    c.text(left(56, 300), "sugar", pos="above left", gap=2, color=SUGAR_COLOUR)
    c.text(right(48, 54), "Epsom salt", pos="above left", gap=2, color=EPSOM_COLOUR)
    c.text(right(100, 39.12), "table salt", pos="right", gap=4, color=SALT_COLOUR)
    c.text(right(100, 10.2), "salicylic acid", pos="right", gap=4, color=SALICYLIC_COLOUR)
    c.text(right(100, 3.8), "benzoic acid", pos="right", gap=4, color=BENZOIC_COLOUR)
    for x in (0, 7.7):
        c.text((x + 0.15, 7.5), "g in 100 g of water", pos="right", gap=0, size="small")
        c.text((x + 5.4, -1.0), "temperature in °C", pos="left", gap=0, size="small")
