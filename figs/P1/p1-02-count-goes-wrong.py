"""P1, Chapter 2, fig:mol-count-goes-wrong. The error of a count by weighing grows with the number of coins."""

from _p1_02 import COIN, EURO1, MARK, RUNNING, TWENTY, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

MINE = TWENTY / 20                                     # g, from the twenty coins of the pocket
SHOWN = [n for n in RUNNING if n >= 10]
OFFICIAL = {n: RUNNING[n] / COIN - n for n in SHOWN}
POCKET = {n: RUNNING[n] / MINE - n for n in SHOWN}
# The text: 250.7 and 249.7 for the bag, and the count from 7.5 g first goes wrong at 182 coins.
assert round(OFFICIAL[250] + 250, 1) == 250.7 and round(POCKET[250] + 250, 1) == 249.7
assert OFFICIAL[150] < 0.5 < OFFICIAL[200] and max(abs(v) for v in POCKET.values()) < 0.5


@figure("p1-02-count-goes-wrong", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="A graph of the computed number less the true number against the number of coins, from 0 to 250. With the "
            "official 7.5 g the points climb from 0 to 0.65 and leave the pale band, which ends at 0.5, near 182 coins. With "
            "7.53 g the points go down to minus 0.34 and stay inside the band.")
def count_goes_wrong(c):
    f = ph.Frame(c, (0, 262), (-0.62, 0.95))
    c.polygon([f(0, -0.5), f(255, -0.5), f(255, 0.5), f(0, 0.5)], fill=tint(MARK, 0.88), color="none", width=0)
    c.path([f(0, 0), f(255, 0)], color="muted", width=0.7)
    f.axes("N", "", "", "", xticks=(50, 100, 150, 200, 250), yticks=(-0.5, 0, 0.5), grid=False, over=(4, 0.03))
    c.path([f(182, -0.62), f(182, 0.5)], color="muted", width=0.8, dash="dashed")
    c.text(f(4, 0.88), "computed less true", pos="right", gap=1)
    c.text(f(179, 0.66), "one coin too many", pos="left", gap=1, color=EURO1)
    c.label(f(182, -0.4), "182", pos="right", gap=3, size="footnotesize")
    for rows, colour, hollow in ((OFFICIAL, EURO1, False), (POCKET, MARK, True)):
        c.path([f(n, v) for n, v in rows.items()], color=colour, width=0.9)
        for n, v in rows.items():
            c.point(f(n, v), r=2.4, color=colour, hollow=hollow)
    c.text(f(96, 0.30), "with 7.50 g", pos="above left", gap=3, color=EURO1)
    c.text(f(96, -0.14), "with 7.53 g", pos="below left", gap=3, color=MARK)
