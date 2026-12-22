"""P1, Chapter 2, fig:mol-ten-thousand-tables. The result of 10,000 virtual kitchens, and of careless ones."""

from _p1_02 import EURO1, EURO2, MARK, NA, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

BARS = ph.read_table("sims/P1/battery-mole/out/tables.csv")
W = 0.04


@figure("p1-02-ten-thousand-tables", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A bar chart of 10,000 simulated results for the number in one mole, from 5.0 to 7.2 times ten to the 23. "
            "The bars make a bell around the true value, 6.02. Two outlines show the same kitchens with one mistake: "
            "with the water vapour forgotten the bell moves left to 5.84, and with no wait it moves right to 6.63.")
def ten_thousand_tables(c):
    f = ph.Frame(c, (5.0, 7.2), (0, 1000))
    f.axes("N_{\\mathrm{A}}", "\\text{kitchens}", "10^{23}\\ mol^{-1}", "", xticks=[5.0, 5.4, 5.8, 6.2, 6.6, 7.0],
           xticklabels=["5.0", "5.4", "5.8", "6.2", "6.6", "7.0"], yticks=range(0, 1001, 200), grid=False,
           over=(0.03, 60))
    low = BARS["NA_from_1e23"]
    for x, n in zip(low, BARS["careful"], strict=True):
        if 5.0 - 1e-9 <= x < 7.2 - W / 2 and n:
            c.polygon([(x, 0), (x + W, 0), (x + W, n), (x, n)], fill=tint(MARK, 0.72), width=0.4, color=MARK)
    for name, colour in (("forgot_the_vapour", EURO2), ("no_wait", EURO1)):
        steps = []
        for x, n in zip(low, BARS[name], strict=True):
            if 5.0 - 1e-9 <= x < 7.2 - W / 2:
                steps += [(x, n), (x + W, n)]
        c.path(steps, color=colour, width=1.4)
    c.segment((NA / 1e23, 0), (NA / 1e23, 960), width=1.0, dash="dashed")
    c.text((NA / 1e23, 960), "true value", pos="right")
    c.text((5.62, 560), "vapour forgotten", pos="left", color=EURO2)
    c.text((6.82, 560), "no wait", pos="right", color=EURO1)
