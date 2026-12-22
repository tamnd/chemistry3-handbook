"""P2, Chapter 2, fig:sol-limiting-ion. The amounts of ex:sol-chalk before and after mixing."""

from _p2_02 import BASE, SOLID, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib import physics as pl

CA, CO3 = 0.0500 * 0.10 * 1000, 0.0250 * 0.10 * 1000      # mmol
CHALK = min(CA, CO3)
ROWS = (("Ca^2+", CA, CA - CHALK, el.colour("Ca")), ("CO3^2-", CO3, CO3 - CHALK, "#9AA3AE"), ("Cl-", 2 * CA, 2 * CA, el.colour("Cl")),
        ("Na+", 2 * CO3, 2 * CO3, el.colour("Na")), ("CaCO3(s)", 0, CHALK, SOLID))
assert 2 * (CA - CHALK) + 2 * CO3 == 2 * CA and round(CHALK * 100.086, 1) == 250.2      # charge; mg of chalk


@figure("p2-02-limiting-ion", size=(FULL, 2.2), kind="graph",
        alt="Pairs of bars in millimoles, pale before and full after. Calcium goes from 5.0 to 2.5, carbonate from 2.5 to "
            "zero, chloride stays at 10, sodium stays at 5.0, and solid calcium carbonate goes from zero to 2.5.")
def limiting_ion(c):
    f = pl.Frame(c, (0, 5), (0, 11), box=(0, 0, 12.4, 4.6))
    f.axes("", "n", yunit="mmol", xticks=[], yticks=[0, 2.5, 5, 7.5, 10], yticklabels=["0", "2.5", "5.0", "7.5", "10"])
    for k, (name, before, after, colour) in enumerate(ROWS):
        for x, n, fill in ((k + 0.14, before, tint(colour, 0.65)), (k + 0.51, after, colour)):
            if n:
                a, b = f(x, 0), f(x + 0.35, n)
                c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color="ink", width=0.5, fill=fill)
            else:
                c.text((f(x + 0.175, 0)[0], f(0, 0.55)[1]), "0")
        c.label((f(k + 0.5, 0)[0], -0.65), ch.tex(name[:-3], "s") if name.endswith("(s)") else ch.tex(name), pos="center")
    for y, k, words in ((8.35, 0.65, "before"), (5.9, 0, "after")):
        a = f(3.75, y)
        c.path([a, (a[0] + 0.7, a[1]), (a[0] + 0.7, a[1] + 0.4), (a[0], a[1] + 0.4)], closed=True, color="ink", width=0.5,
               fill=tint(SOLID, k) if k else SOLID)
        c.text((a[0] + 0.95, a[1] + 0.2), words, pos="right", gap=0)
