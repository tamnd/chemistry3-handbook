"""P7, Chapter 7, fig:btv-ladder-of-exchange. The exchange current density of hydrogen on thirteen metals."""

from _p7 import STRUT, measured, page
from _p7_07 import LADDER, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert len(LADDER) == 13 and round(LADDER[0][1] - LADDER[-1][1], 1) == 9.3


@figure("p7-07-ladder-of-exchange", size=(FULL, 3.55), kind="graph",
        alt="Thirteen metals, one in each row, with a dot at the exchange current density of hydrogen on an axis with powers of ten. From the fastest to the "
            "slowest: palladium, platinum, rhodium and iridium near ten to the minus 3 to minus 4 amperes for each square centimetre, nickel, gold and "
            "tungsten near minus 5 to 6, niobium, titanium, then cadmium, manganese, lead and mercury between minus 11 and minus 12.")
def ladder(c):
    page(c, FULL, 3.55)
    n = len(LADDER)
    f = ph.Frame(c, (-13, -2), (0, n), box=(3.0, 1.25, 12.8, 8.7))
    f.axes("", "", "", "", xticks=range(-13, -1), xticklabels=[f"10^{{{k}}}" if k % 2 else "" for k in range(-13, -1)], yticks=(), over=0.12)
    names(c, f, r"exchange current density $j_0$ of hydrogen, A/cm²", "", down=0.9)
    for k, (metal, lg) in enumerate(LADDER):
        y = n - 0.5 - k
        c.segment(f(-13, y), f(lg, y), color="muted", width=0.6)
        c.text(f(-13, y), STRUT + metal, pos="left", gap=4)
    measured(c, [f(lg, n - 0.5 - k) for k, (_, lg) in enumerate(LADDER)], colour="accent", r=0.1)
